"""The taskboard token never leaks through repr or str of the settings."""

import pytest
from agents_common.settings import load_settings

from agents_app_connector.settings import Settings

pytestmark = pytest.mark.critical


def test_taskboard_token_not_in_repr(monkeypatch):
    monkeypatch.setenv("APPCONN_DATABASE_URL", "postgresql://u:p@db/x")
    monkeypatch.setenv("APPCONN_ORCHESTRATOR_URL", "http://orch:8000")
    monkeypatch.setenv("APPCONN_ORCHESTRATOR_TOKEN", "orch-token")
    monkeypatch.setenv("APPCONN_TASKBOARD_URL", "http://taskboard-delegate:8003")
    monkeypatch.setenv("APPCONN_TASKBOARD_TOKEN", "secret-value-xyz")
    s = load_settings(Settings)
    assert "secret-value-xyz" not in repr(s) and "secret-value-xyz" not in str(s)
