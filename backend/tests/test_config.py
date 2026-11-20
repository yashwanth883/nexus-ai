import os
from unittest import mock
from app.core.config import Settings


def test_default_settings():
    """
    Verify default settings values when no environment overrides are set.
    """
    settings = Settings()
    assert settings.PROJECT_NAME == "Nexus AI"
    assert settings.APP_ENV == "development"
    assert settings.DEBUG is True
    assert settings.API_V1_STR == "/api/v1"
    assert "http://localhost:5173" in settings.cors_origins
    assert "http://127.0.0.1:5173" in settings.cors_origins


def test_environment_variable_override():
    """
    Verify pydantic-settings reads and overrides settings from environment variables.
    """
    custom_env = {
        "PROJECT_NAME": "Nexus AI Production",
        "APP_ENV": "production",
        "DEBUG": "False",
        "PORT": "9000",
        "ALLOWED_ORIGINS": "https://nexusai.com, https://app.nexusai.com/",
    }
    with mock.patch.dict(os.environ, custom_env, clear=False):
        settings = Settings()
        assert settings.PROJECT_NAME == "Nexus AI Production"
        assert settings.APP_ENV == "production"
        assert settings.DEBUG is False
        assert settings.PORT == 9000
        # Check trailing slash stripped and trimmed
        assert settings.cors_origins == ["https://nexusai.com", "https://app.nexusai.com"]


def test_cors_origins_empty_string():
    """
    Verify handling when ALLOWED_ORIGINS is empty.
    """
    with mock.patch.dict(os.environ, {"ALLOWED_ORIGINS": ""}):
        settings = Settings()
        assert settings.cors_origins == []

