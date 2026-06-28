"""
tests/test_skills.py
Unit tests for DEX skill modules.
Run: pytest tests/
"""

import pytest
from unittest.mock import MagicMock, patch
from skills.time_skill import TimeSkill
from skills.weather_skill import WeatherSkill
from skills.app_skill import AppSkill
from skills.web_skill import WebSkill


@pytest.fixture
def mock_config():
    config = MagicMock()
    config.weather_api_key = "test_key"
    config.default_city = "Dallas"
    return config


class TestTimeSkill:
    def test_can_handle_time(self, mock_config):
        skill = TimeSkill(mock_config)
        assert skill.can_handle("what time is it") is True

    def test_can_handle_date(self, mock_config):
        skill = TimeSkill(mock_config)
        assert skill.can_handle("what day is today") is True

    def test_cannot_handle_weather(self, mock_config):
        skill = TimeSkill(mock_config)
        assert skill.can_handle("what is the weather") is False

    def test_execute_returns_string(self, mock_config):
        skill = TimeSkill(mock_config)
        result = skill.execute("what time is it")
        assert isinstance(result, str)
        assert len(result) > 0


class TestWeatherSkill:
    def test_can_handle(self, mock_config):
        skill = WeatherSkill(mock_config)
        assert skill.can_handle("weather in Dallas") is True

    def test_extract_city(self, mock_config):
        skill = WeatherSkill(mock_config)
        city = skill._extract_city("weather in Austin")
        assert city == "Austin"

    def test_no_api_key(self, mock_config):
        mock_config.weather_api_key = ""
        skill = WeatherSkill(mock_config)
        result = skill._get_weather("Dallas")
        assert "not configured" in result.lower()


class TestAppSkill:
    def test_can_handle_open_chrome(self, mock_config):
        skill = AppSkill(mock_config)
        assert skill.can_handle("open chrome") is True

    def test_cannot_handle_unknown(self, mock_config):
        skill = AppSkill(mock_config)
        assert skill.can_handle("open minecraft") is False

    def test_extract_app(self, mock_config):
        skill = AppSkill(mock_config)
        assert skill._extract_app("open spotify") == "spotify"


class TestWebSkill:
    def test_can_handle_search(self, mock_config):
        skill = WebSkill(mock_config)
        assert skill.can_handle("search for python tutorials") is True

    def test_can_handle_who_is(self, mock_config):
        skill = WebSkill(mock_config)
        assert skill.can_handle("who is Elon Musk") is True

    def test_extract_query(self, mock_config):
        skill = WebSkill(mock_config)
        query = skill._extract_query("search python tutorials")
        assert "python" in query
