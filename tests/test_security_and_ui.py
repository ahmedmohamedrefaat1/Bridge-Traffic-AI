"""Security hygiene, configuration, local key storage, and Streamlit AppTest UI verification."""
from __future__ import annotations

import os
import re
from pathlib import Path

import pytest

from src.config import (
    PROJECT_ROOT,
    clear_saved_gemini_api_key,
    get_gemini_api_key,
    load_saved_gemini_api_key,
    save_gemini_api_key_locally,
)

SECRET_REGEXES = [
    re.compile(r"AIza[0-9A-Za-z\-_]{20,}"),
    re.compile(r"AQ\.[0-9A-Za-z\-_]{8,}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
]

HARDCODED_DEV_PATH_REGEX = re.compile(
    r"(C:\\Users\\NOUR SOFT|E:\\BridgeTrafficAI_BuildTemp|E:\\Anaconda)",
    re.IGNORECASE,
)


def test_no_hardcoded_secrets_or_developer_paths_in_source() -> None:
    """Ensure no API keys, key fragments, or developer machine paths exist in tracked code."""
    scan_targets = [
        PROJECT_ROOT / "app.py",
        PROJECT_ROOT / ".env.example",
        PROJECT_ROOT / ".streamlit" / "config.toml",
        *(PROJECT_ROOT / "src").rglob("*.py"),
        *(PROJECT_ROOT / "packaging").rglob("*.py"),
        *(PROJECT_ROOT / "packaging").rglob("*.toml"),
    ]
    for path in scan_targets:
        if not path.exists() or not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for pat in SECRET_REGEXES:
            assert not pat.search(text), f"Potential secret pattern {pat.pattern} found in {path}"
        assert not HARDCODED_DEV_PATH_REGEX.search(text), (
            f"Hardcoded developer path found in {path}"
        )


def test_streamlit_configs_enable_xsrf_and_cors() -> None:
    """Verify both root and packaging Streamlit configs keep XSRF and CORS enabled."""
    for cfg in (
        PROJECT_ROOT / ".streamlit" / "config.toml",
        PROJECT_ROOT / "packaging" / "templates" / "streamlit_config.toml",
    ):
        assert cfg.exists(), f"Missing Streamlit config: {cfg}"
        content = cfg.read_text(encoding="utf-8")
        assert "enableXsrfProtection = true" in content
        assert "enableCORS = true" in content
        assert "enableXsrfProtection = false" not in content


def test_local_gemini_key_storage_lifecycle(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Verify saving, loading, and clearing a local Gemini key in an isolated directory."""
    monkeypatch.setenv("BRIDGE_TRAFFIC_USER_DATA_DIR", str(tmp_path))
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)

    assert load_saved_gemini_api_key() is None
    assert get_gemini_api_key() is None

    saved_path = save_gemini_api_key_locally("TEST_LOCAL_KEY_VALUE_12345")
    assert saved_path.exists()
    assert load_saved_gemini_api_key() == "TEST_LOCAL_KEY_VALUE_12345"
    assert get_gemini_api_key() == "TEST_LOCAL_KEY_VALUE_12345"

    clear_saved_gemini_api_key()
    assert not saved_path.exists()
    assert load_saved_gemini_api_key() is None


def test_streamlit_app_smoke_render_ar_and_en() -> None:
    """Render app.py via Streamlit AppTest in Arabic and English and verify zero exceptions."""
    from streamlit.testing.v1 import AppTest

    at = AppTest.from_file(str(PROJECT_ROOT / "app.py"), default_timeout=45)
    at.run()
    assert not at.exception, f"Arabic initial render raised exception: {at.exception}"

    # Switch language to English and rerun
    at.session_state["ui_lang"] = "en"
    at.session_state["active_view"] = "exec_summary"
    at.run()
    assert not at.exception, f"English Executive Summary raised exception: {at.exception}"

    # Verify remaining views render cleanly without exceptions
    for view_name in ("traffic_analysis", "pedestrian_bridge", "data_qa"):
        at.session_state["active_view"] = view_name
        at.run()
        assert not at.exception, f"View '{view_name}' raised exception: {at.exception}"
