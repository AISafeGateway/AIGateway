from fastapi.testclient import TestClient
from gateway.app.main import app
import os
import pytest
client = TestClient(app)

def test_no_message_sent():
    response = client.post("/v1/chat/completions", json={"model": "x"})
    assert response.status_code == 422

def test_invalid_message_sent():
    response = client.post("/v1/chat/completions", json={
        "model": "x",
        "message": "hello" #el mensaje tiene que ser en una lista
    })

    assert response.status_code == 422