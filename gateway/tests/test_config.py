import pytest
import importlib
import os
import gateway.app.main

def test_missing_model_raises_error(monkeypatch):
    monkeypatch.delenv("MODEL", raising=False)
    monkeypatch.setenv("OLLAMA_URL", "http://localhost:11434")

    with pytest.raises(RuntimeError, match="No model provided"):
        importlib.reload(gateway.app.main)

    # Restaurar y recargar para no romper otros tests
    monkeypatch.setenv("MODEL", "test-model")
    importlib.reload(gateway.app.main)

def test_missing_url_raises_error(monkeypatch):
    monkeypatch.setenv("MODEL", "test-model")
    monkeypatch.delenv("OLLAMA_URL", raising=False)

    with pytest.raises(RuntimeError, match="No URL provided"):
        importlib.reload(gateway.app.main)

    # Restaurar y recargar
    monkeypatch.setenv("OLLAMA_URL", "http://localhost:11434")
    importlib.reload(gateway.app.main)