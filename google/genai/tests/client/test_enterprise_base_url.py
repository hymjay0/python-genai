"""Tests for enterprise base URL configurations."""

import os
import pytest

from google import genai
from google.genai import types
from google.genai import _base_url


class TestEnterpriseBaseUrl:
    """Test cases for enterprise base URL configurations."""

    def test_custom_base_url_gemini_api(self):
        """Test custom base URL for Gemini API."""
        custom_base_url = "https://enterprise-proxy.com/generativelanguage.googleapis.com/"
        
        client = genai.Client(
            api_key="test-api-key",
            http_options=types.HttpOptions(base_url=custom_base_url)
        )
        
        assert client.models._api_client.get_read_only_http_options()["base_url"] == custom_base_url
        assert not client.models._api_client.vertexai

    def test_custom_base_url_vertex_ai(self):
        """Test custom base URL for Vertex AI."""
        custom_base_url = "https://enterprise-proxy.com/aiplatform.googleapis.com/"
        
        client = genai.Client(
            vertexai=True,
            project="test-project",
            location="us-central1",
            http_options=types.HttpOptions(base_url=custom_base_url)
        )
        
        assert client.models._api_client.get_read_only_http_options()["base_url"] == custom_base_url
        assert client.models._api_client.vertexai

    def test_environment_variable_gemini_base_url(self, monkeypatch):
        """Test setting base URL via environment variable for Gemini API."""
        custom_base_url = "https://env-proxy.com/generativelanguage.googleapis.com/"
        monkeypatch.setenv("GOOGLE_GEMINI_BASE_URL", custom_base_url)
        
        client = genai.Client(api_key="test-api-key")
        
        assert client.models._api_client.get_read_only_http_options()["base_url"] == custom_base_url

    def test_environment_variable_vertex_base_url(self, monkeypatch):
        """Test setting base URL via environment variable for Vertex AI."""
        custom_base_url = "https://env-proxy.com/aiplatform.googleapis.com/"
        monkeypatch.setenv("GOOGLE_VERTEX_BASE_URL", custom_base_url)
        
        client = genai.Client(
            vertexai=True,
            project="test-project",
            location="us-central1"
        )
        
        assert client.models._api_client.get_read_only_http_options()["base_url"] == custom_base_url

    def test_global_default_base_urls(self):
        """Test setting global default base URLs."""
        gemini_url = "https://global-gemini-proxy.com/generativelanguage.googleapis.com/"
        vertex_url = "https://global-vertex-proxy.com/aiplatform.googleapis.com/"
        
        _base_url.set_default_base_urls(gemini_url=gemini_url, vertex_url=vertex_url)
        
        # Test Gemini client
        gemini_client = genai.Client(api_key="test-api-key")
        assert gemini_client.models._api_client.get_read_only_http_options()["base_url"] == gemini_url
        
        # Test Vertex AI client
        vertex_client = genai.Client(
            vertexai=True,
            project="test-project",
            location="us-central1"
        )
        assert vertex_client.models._api_client.get_read_only_http_options()["base_url"] == vertex_url
        
        # Clean up
        _base_url.set_default_base_urls(gemini_url=None, vertex_url=None)

    def test_priority_order_http_options_overrides_global(self):
        """Test that HttpOptions base_url overrides global defaults."""
        global_url = "https://global-proxy.com/generativelanguage.googleapis.com/"
        http_options_url = "https://http-options-proxy.com/generativelanguage.googleapis.com/"
        
        _base_url.set_default_base_urls(gemini_url=global_url, vertex_url=None)
        
        client = genai.Client(
            api_key="test-api-key",
            http_options=types.HttpOptions(base_url=http_options_url)
        )
        
        # HttpOptions should take precedence
        assert client.models._api_client.get_read_only_http_options()["base_url"] == http_options_url
        
        # Clean up
        _base_url.set_default_base_urls(gemini_url=None, vertex_url=None)

    def test_priority_order_global_overrides_environment(self, monkeypatch):
        """Test that global defaults override environment variables."""
        env_url = "https://env-proxy.com/generativelanguage.googleapis.com/"
        global_url = "https://global-proxy.com/generativelanguage.googleapis.com/"
        
        monkeypatch.setenv("GOOGLE_GEMINI_BASE_URL", env_url)
        _base_url.set_default_base_urls(gemini_url=global_url, vertex_url=None)
        
        client = genai.Client(api_key="test-api-key")
        
        # Global defaults should take precedence over environment
        assert client.models._api_client.get_read_only_http_options()["base_url"] == global_url
        
        # Clean up
        _base_url.set_default_base_urls(gemini_url=None, vertex_url=None)

    def test_enterprise_headers_and_timeout(self):
        """Test enterprise configuration with custom headers and timeout."""
        custom_base_url = "https://enterprise-proxy.com/generativelanguage.googleapis.com/"
        custom_headers = {
            "X-Company-ID": "test-company",
            "X-Request-ID": "test-request-123"
        }
        custom_timeout = 45000  # 45 seconds
        
        client = genai.Client(
            api_key="test-api-key",
            http_options=types.HttpOptions(
                base_url=custom_base_url,
                headers=custom_headers,
                timeout=custom_timeout
            )
        )
        
        http_options = client.models._api_client.get_read_only_http_options()
        assert http_options["base_url"] == custom_base_url
        assert http_options["timeout"] == custom_timeout
        
        # Check that custom headers are merged with default headers
        assert "X-Company-ID" in http_options["headers"]
        assert http_options["headers"]["X-Company-ID"] == "test-company"
        assert "X-Request-ID" in http_options["headers"]
        assert http_options["headers"]["X-Request-ID"] == "test-request-123"
        # Default headers should still be present
        assert "Content-Type" in http_options["headers"]
        assert "x-goog-api-key" in http_options["headers"]

    def test_enterprise_client_args(self):
        """Test enterprise configuration with custom client arguments."""
        custom_base_url = "https://enterprise-proxy.com/generativelanguage.googleapis.com/"
        custom_client_args = {
            "verify": "/path/to/custom/cert.pem",
            "timeout": 60.0
        }
        
        client = genai.Client(
            api_key="test-api-key",
            http_options=types.HttpOptions(
                base_url=custom_base_url,
                client_args=custom_client_args
            )
        )
        
        http_options = client.models._api_client.get_read_only_http_options()
        assert http_options["base_url"] == custom_base_url
        assert http_options["client_args"]["verify"] == "/path/to/custom/cert.pem"
        assert http_options["client_args"]["timeout"] == 60.0

    def test_websocket_base_url_conversion(self):
        """Test that custom base URLs are properly converted for WebSocket connections."""
        custom_base_url = "https://enterprise-proxy.com/generativelanguage.googleapis.com/"
        
        client = genai.Client(
            api_key="test-api-key",
            http_options=types.HttpOptions(base_url=custom_base_url)
        )
        
        # Test WebSocket URL conversion
        websocket_url = client.models._api_client._websocket_base_url()
        expected_websocket_url = "wss://enterprise-proxy.com/generativelanguage.googleapis.com/"
        assert websocket_url == expected_websocket_url

    def test_async_client_custom_base_url(self):
        """Test that async client also uses custom base URL."""
        custom_base_url = "https://enterprise-proxy.com/generativelanguage.googleapis.com/"
        
        client = genai.Client(
            api_key="test-api-key",
            http_options=types.HttpOptions(base_url=custom_base_url)
        )
        
        # Async client should use the same base URL
        assert client.aio.models._api_client.get_read_only_http_options()["base_url"] == custom_base_url
