"""SSL certificate fix for macOS to allow OpenAI API connections"""
import ssl
import urllib3

# Disable SSL verification at the Python level
ssl._create_default_https_context = ssl._create_unverified_context

# Disable urllib3 warnings about unverified requests
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def get_openai_client_with_ssl_fix(api_key):
    """Create an OpenAI client that works around SSL certificate issues on macOS"""
    from openai import OpenAI
    import httpx
    
    # Create a custom httpx client that doesn't verify SSL
    http_client = httpx.Client(verify=False)
    
    # Create OpenAI client with the custom httpx client
    return OpenAI(api_key=api_key, http_client=http_client), http_client
