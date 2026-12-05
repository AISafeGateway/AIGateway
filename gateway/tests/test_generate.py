import json

import httpx
from fastapi.testclient import TestClient
from gateway.app.main import app
import os
import pytest
client = TestClient(app)


def test_valid_response_to_valid_request(httpx_mock):
    url = os.getenv("OLLAMA_URL") #getting URL from confest.py
    # What fake AI model returns
    httpx_mock.add_response(
        method="POST",
        url=url+"/v1/chat/completions",
        json={"choices": [{"message": {"content": "hello from AI"}}]},
        status_code=200,
    )

    # What client sends
    response = client.post(
        "/v1/chat/completions",
        json={
            "model": "other-model", #model needs to be ignored
            "messages": [{"role": "user", "content": "hello from client"}],
        }
    )

    #check if request is ok
    assert response.status_code == 200
    # check if the content of json received is the one sent by AI model
    assert response.json()["choices"][0]["message"]["content"] == "hello from AI"

    #check if last request sent by client had test-model instead of model sent by client
    request = httpx_mock.get_request()
    body = json.loads(request.read())
    assert body["model"] == "test-model"

def test_ollama_down(httpx_mock):
    url = os.getenv("OLLAMA_URL")

    def raise_exception(request):
        raise httpx.ConnectError("Connexion error")

    httpx_mock.add_callback(
        raise_exception,
        method="POST",
        url=url+"/v1/chat/completions",
    )

    response = client.post(
        "/v1/chat/completions",
        json = {
            "model": "other-model",
            "messages": [{"role": "user", "content": "hello from client"}],
        }
    )

    assert response.status_code == 503
    assert response.json()["detail"] == "Server unavailable"

def test_ollama_timeout(httpx_mock):
    url = os.getenv("OLLAMA_URL")

    def raise_exception(request):
        raise httpx.ReadTimeout("Timeout error")

    httpx_mock.add_callback(
        raise_exception,
        method="POST",
        url=url + "/v1/chat/completions",
    )

    response = client.post(
        "/v1/chat/completions",
        json={
            "model": "other-model",
            "messages": [{"role": "user", "content": "hello from client"}],
        }
    )

    assert response.status_code == 504
    assert response.json()["detail"] == "Gateway timed out"

def test_ollama_other_errors(httpx_mock):
    url = os.getenv("OLLAMA_URL")
    httpx_mock.add_response(
        method="POST",
        url = url + "/v1/chat/completions",
        status_code=500
    )

    response = client.post(
        "/v1/chat/completions",
        json={
            "model": "other-model",
            "messages": [{"role": "user", "content": "hello from client"}],
        }
    )

    assert response.status_code == 502
    assert response.json()["detail"] == "Upstream error"

def test_model_not_available(httpx_mock):
    url = os.getenv("OLLAMA_URL")
    httpx_mock.add_response(
        method="POST",
        url=url + "/v1/chat/completions",
        status_code=404
    )

    response = client.post(
        "/v1/chat/completions",
        json={
            "model": "other-model",
            "messages": [{"role": "user", "content": "hello from client"}],
        }
    )

    assert response.status_code == 502
    assert response.json()["detail"] == "Model not available"

def test_extra_fields(httpx_mock):
    url = os.getenv("OLLAMA_URL")
    httpx_mock.add_response(
        method="POST",
        url=url+"/v1/chat/completions",
        json={"choices": [{"message": {"content": "hello from AI"}}]},
        status_code=200,
    )

    response = client.post(
        "/v1/chat/completions",
        json={
            "model": "other-model",
            "messages": [{"role": "user", "content": "hello from client"}],
            "temperature": 0.7,
            "stream" : True,
            "other_field" : 123
        }
    )

    assert response.status_code == 200
    body = json.loads(httpx_mock.get_request().read())
    assert body["temperature"] == 0.7
    assert body["stream"] is True