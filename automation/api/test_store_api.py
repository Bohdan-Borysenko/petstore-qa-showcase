import requests
import pytest

BASE_URL = "https://petstore.swagger.io/v2"

def test_create_valid_order():
    """Creating an order with an existing (conditional) pet."""
    payload = {
        "id": 20001,
        "petId": 12345,     
        "quantity": 2,
        "shipDate": "2026-06-01T10:00:00Z",
        "status": "placed",
        "complete": False
    }
    r = requests.post(f"{BASE_URL}/store/order", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert data["id"] == 20001
    assert data["petId"] == 12345
    requests.delete(f"{BASE_URL}/store/order/20001")


@pytest.mark.xfail(reason="Bug: The server allows creating an order with a non-existent petId. See Issue #2")
def test_order_with_nonexistent_pet():
    """TC-08: Creating an order with a deliberately non-existent petId."""
    payload = {
        "id": 20002,
        "petId": 999999999,  
        "quantity": 1,
        "status": "placed",
        "complete": True
    }
    r = requests.post(f"{BASE_URL}/store/order", json=payload)
    assert r.status_code == 400, f"Expected 400, received {r.status_code}"


@pytest.mark.xfail(reason="Bug: GET /store/order/{orderId} for a non-existent order returns 200 instead of 404. See Issue #4")
def test_get_nonexistent_order():
    """Receiving an order with a deliberately non-existent ID."""
    order_id = 999999
    r = requests.get(f"{BASE_URL}/store/order/{order_id}")
    assert r.status_code == 404, f"Expected 400, received {r.status_code}"


@pytest.mark.xfail(reason="Bug: PUT /user/{username} for a non-existent user creates a new record instead of 404. See Issue #5")
def test_update_nonexistent_user():
    """Updating a user who is not logged in."""
    username = "ghost_user_999"
    payload = {
        "id": 40001,
        "username": username,
        "firstName": "Ghost",
        "lastName": "User",
        "email": "ghost@example.com",
        "password": "12345",
        "phone": "000000000",
        "userStatus": 0
    }
    requests.delete(f"{BASE_URL}/user/{username}")
    
    r = requests.put(f"{BASE_URL}/user/{username}", json=payload)
    assert r.status_code == 404, f"Expected 400, received {r.status_code}"
    if r.status_code in [200, 201]:
        requests.delete(f"{BASE_URL}/user/{username}")