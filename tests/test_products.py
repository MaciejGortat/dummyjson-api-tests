from pydantic import ValidationError
from schemas.product_schema import ProductModel
import pytest
import requests

def test_is_valid_json(api_client, base_url):
    """Verify that the endpoint returns an 'application/json' Content-Type header and a non-empty, valid JSON body."""
    response = api_client.get(f"{base_url}/products/1")
    assert "application/json" in response.headers.get("Content-Type", "")
    try:
        data = response.json()
    except requests.exceptions.JSONDecodeError:
        pytest.fail("Server response is not a valid JSON")
    assert data is not None

def test_product_json_schema(api_client, base_url):
    """Verify that a single product response validates against the Pydantic schema and returns the correct product ID."""
    response = api_client.get(f"{base_url}/products/1")
    assert response.status_code == 200
    try:
        product = ProductModel(**response.json())
        assert product.id == 1
    except ValidationError as e:
        pytest.fail(f"JSON response does not match the expected schema:\n{e}")

def test_get_single_product_success(api_client, base_url):
    """Verify fetching a single product by valid ID returns 200 and matches schema."""
    response = api_client.get(f"{base_url}/products/1")
    assert response.status_code == 200
    assert "application/json" in response.headers.get("Content-Type", "")
    product = ProductModel(**response.json())
    assert product.id == 1
    assert len(product.title) > 0

def test_get_product_list_success(api_client, base_url):
    """Verify fetching product list returns 200 and valid pagination metadata."""
    response = api_client.get(f"{base_url}/products")
    assert response.status_code == 200
    data = response.json()
    assert "products" in data
    assert isinstance(data["products"], list)
    assert len(data["products"]) > 0
    assert data["total"] > 0
    assert data["limit"] == 30

def test_add_new_product_success(api_client, base_url):
    """Verify creating a new product returns successful status and assigned ID."""
    payload = {
        "title": "Testing product",
        "price": 49.99,
        "category": "electronics",
    }
    response = api_client.post(f"{base_url}/products/add", json=payload)
    assert response.status_code in (200, 201)
    data = response.json()
    assert "id" in data
    assert data["title"] == payload["title"]
    assert data["price"] == payload["price"]

def test_get_non_existent_product(api_client, base_url):
    """Verify that requesting a non-existent product ID returns 404 Not Found with an appropriate error message."""
    response = api_client.get(f"{base_url}/products/999999")
    assert response.status_code == 404
    assert "not found" in response.json().get("message", "").lower()

def test_search_product_no_results(api_client, base_url):
    """Verify that searching for a non-existent product query returns 200 OK with an empty products list and zero total count."""
    response = api_client.get(f"{base_url}/products/search?q=nonexistent_query_123")
    assert response.status_code == 200
    data = response.json()
    assert data["products"] == []
    assert data["total"] == 0

def test_product_request_timeout(api_client, base_url):
    """Verify that request times out if the server delay exceeds client timeout."""
    with pytest.raises(requests.exceptions.Timeout) as exc_info:
        api_client.get(f"{base_url}/products/1?delay=2000", timeout=1.0)
    assert "timed out" in str(exc_info.value).lower()

def test_product_request_within_delay_limit(api_client, base_url):
    """Verify successful response when delay is within client timeout threshold."""
    response = api_client.get(f"{base_url}/products/1?delay=500", timeout=2.0)
    assert response.status_code == 200

@pytest.mark.parametrize(
    "query",
    [
        "!@#$%^&*()",
        "' OR '1'='1",
    ],
)
def test_search_products_special_characters(api_client, base_url, query):
    """Verify search handles special characters gracefully without 500 error."""
    response = api_client.get(f"{base_url}/products/search", params={"q": query})

    assert response.status_code == 200
    assert isinstance(response.json()["products"], list)

def test_search_products_whitespace_returns_bad_request(api_client, base_url):
    """Verify searching with whitespace only returns 400 Bad Request."""
    response = api_client.get(f"{base_url}/products/search", params={"q": "   "})

    assert response.status_code == 400
    assert "Invalid 'q'" in response.json().get("message", "")