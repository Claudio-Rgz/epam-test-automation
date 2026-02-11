import requests
from bs4 import BeautifulSoup

base_url = 'https://http.cat/status/'

def get_HTTP_response(base_url, code):
    try:
        response = requests.get(f'{base_url}{code}')
        response.raise_for_status()

        soup = BeautifulSoup(response.content, 'html.parser')

        status_code = response.status_code
        content_type = response.headers.get('Content-Type')
        h1_header = soup.find(class_="text-center my-12")

        return status_code, content_type, response, h1_header

    except requests.exceptions.HTTPError as err:
        print(f"HTTP Error: {err}")

def assert_html_data(response, status_code, content_type):
        assert status_code == 200, f"Expected 200, got {response.status_code}"
        assert content_type == "text/html", f"Expected 'text/html', got {content_type}"

def test_1xx_code():
    code = "100"
    status_code, content_type, response, h1_header = get_HTTP_response(base_url=base_url, code=code)
    
    assert_html_data(response=response, status_code=status_code, content_type=content_type)

def test_2xx_code():
    code = "204"
    status_code, content_type, response, h1_header = get_HTTP_response(base_url=base_url, code=code)
    
    assert_html_data(response=response, status_code=status_code, content_type=content_type)

def test_3xx_code():
    code = "301"
    status_code, content_type, response, h1_header = get_HTTP_response(base_url=base_url, code=code)
    
    assert_html_data(response=response, status_code=status_code, content_type=content_type)

def test_403_code():
    code = "403"
    status_code, content_type, response, h1_header = get_HTTP_response(base_url=base_url, code=code)
    
    assert_html_data(response=response, status_code=status_code, content_type=content_type)
    assert "403", "Forbidden" in h1_header

def test_407_code():
    code = "407"
    status_code, content_type, response, h1_header = get_HTTP_response(base_url=base_url, code=code)
    
    assert_html_data(response=response, status_code=status_code, content_type=content_type)
    assert "407", "Proxy Authentication Required" in h1_header

def test_5xx_code():
    code = "507"
    status_code, content_type, response, h1_header = get_HTTP_response(base_url=base_url, code=code)
    
    assert_html_data(response=response, status_code=status_code, content_type=content_type)