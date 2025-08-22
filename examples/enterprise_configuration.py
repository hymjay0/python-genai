"""
Enterprise Configuration Examples for Google GenAI SDK

This file demonstrates how to configure the Google GenAI SDK for enterprise
environments with custom base URLs, proxies, and other enterprise-specific settings.
"""

import os
from google import genai
from google.genai import types


def example_custom_base_url_gemini():
    """Example: Using custom base URL for Gemini API in enterprise environment."""
    print("=== Custom Base URL for Gemini API ===")
    
    # Method 1: Using HttpOptions (recommended)
    client = genai.Client(
        api_key='your-api-key',
        http_options=types.HttpOptions(
            base_url='https://your-internal-proxy.com/generativelanguage.googleapis.com/'
        )
    )
    
    # Method 2: Using environment variable
    os.environ['GOOGLE_GEMINI_BASE_URL'] = 'https://your-internal-proxy.com/generativelanguage.googleapis.com/'
    client = genai.Client(api_key='your-api-key')
    
    print("Client configured with custom base URL for Gemini API")


def example_custom_base_url_vertex():
    """Example: Using custom base URL for Vertex AI in enterprise environment."""
    print("=== Custom Base URL for Vertex AI ===")
    
    # Method 1: Using HttpOptions (recommended)
    client = genai.Client(
        vertexai=True,
        project='your-project-id',
        location='us-central1',
        http_options=types.HttpOptions(
            base_url='https://your-internal-proxy.com/aiplatform.googleapis.com/'
        )
    )
    
    # Method 2: Using environment variable
    os.environ['GOOGLE_VERTEX_BASE_URL'] = 'https://your-internal-proxy.com/aiplatform.googleapis.com/'
    client = genai.Client(
        vertexai=True,
        project='your-project-id',
        location='us-central1'
    )
    
    print("Client configured with custom base URL for Vertex AI")


def example_global_default_base_urls():
    """Example: Setting global default base URLs for all clients."""
    print("=== Global Default Base URLs ===")
    
    from google.genai import _base_url
    
    # Set default base URLs for all clients
    _base_url.set_default_base_urls(
        gemini_url='https://your-internal-proxy.com/generativelanguage.googleapis.com/',
        vertex_url='https://your-internal-proxy.com/aiplatform.googleapis.com/'
    )
    
    # Now all clients will use these base URLs by default
    gemini_client = genai.Client(api_key='your-api-key')
    vertex_client = genai.Client(
        vertexai=True,
        project='your-project-id',
        location='us-central1'
    )
    
    print("Global default base URLs configured")


def example_enterprise_proxy_configuration():
    """Example: Complete enterprise configuration with proxy and custom base URL."""
    print("=== Complete Enterprise Configuration ===")
    
    # Set up environment variables for proxy
    os.environ['HTTPS_PROXY'] = 'http://username:password@proxy.company.com:8080'
    os.environ['SSL_CERT_FILE'] = '/path/to/company/cert.pem'
    
    # Create client with custom base URL and additional HTTP options
    client = genai.Client(
        api_key='your-api-key',
        http_options=types.HttpOptions(
            base_url='https://your-internal-proxy.com/generativelanguage.googleapis.com/',
            timeout=30000,  # 30 seconds timeout
            headers={
                'X-Custom-Header': 'enterprise-value',
                'User-Agent': 'Company-App/1.0'
            },
            client_args={
                'verify': '/path/to/company/cert.pem',
                'proxies': {
                    'http': 'http://username:password@proxy.company.com:8080',
                    'https': 'http://username:password@proxy.company.com:8080'
                }
            }
        )
    )
    
    print("Enterprise client configured with proxy and custom settings")


def example_priority_order_demonstration():
    """Example: Demonstrating the priority order of base URL resolution."""
    print("=== Base URL Priority Order ===")
    
    from google.genai import _base_url
    
    # 1. Set environment variable (lowest priority)
    os.environ['GOOGLE_GEMINI_BASE_URL'] = 'https://env-proxy.com/generativelanguage.googleapis.com/'
    
    # 2. Set global defaults (medium priority)
    _base_url.set_default_base_urls(
        gemini_url='https://global-proxy.com/generativelanguage.googleapis.com/',
        vertex_url='https://global-proxy.com/aiplatform.googleapis.com/'
    )
    
    # 3. Use HttpOptions (highest priority)
    client = genai.Client(
        api_key='your-api-key',
        http_options=types.HttpOptions(
            base_url='https://http-options-proxy.com/generativelanguage.googleapis.com/'
        )
    )
    
    print("Priority order: HttpOptions > Global Defaults > Environment Variables")


def example_secure_enterprise_setup():
    """Example: Secure enterprise setup with custom certificates and headers."""
    print("=== Secure Enterprise Setup ===")
    
    client = genai.Client(
        api_key='your-api-key',
        http_options=types.HttpOptions(
            base_url='https://secure-proxy.company.com/generativelanguage.googleapis.com/',
            headers={
                'Authorization': 'Bearer your-internal-token',
                'X-Company-ID': 'your-company-id',
                'X-Request-ID': 'unique-request-id'
            },
            client_args={
                'verify': '/path/to/company/ca-bundle.crt',
                'cert': ('/path/to/client.crt', '/path/to/client.key'),
                'timeout': 60.0
            },
            async_client_args={
                'verify': '/path/to/company/ca-bundle.crt',
                'cert': ('/path/to/client.crt', '/path/to/client.key'),
                'timeout': 60.0
            }
        )
    )
    
    print("Secure enterprise client configured")


if __name__ == "__main__":
    # Run examples (commented out to avoid actual API calls)
    print("Enterprise Configuration Examples")
    print("=" * 50)
    
    # Uncomment the examples you want to run:
    # example_custom_base_url_gemini()
    # example_custom_base_url_vertex()
    # example_global_default_base_urls()
    # example_enterprise_proxy_configuration()
    # example_priority_order_demonstration()
    # example_secure_enterprise_setup()
    
    print("\nExamples ready to run. Uncomment the desired examples above.")
