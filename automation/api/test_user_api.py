import requests
import pytest

BASE_URL = "https://petstore.swagger.io/v2"

def test_create_valid_user():
    """Creating a user with correct data."""
    payload = {
        "id": 30001,
        "username": "testuser1",
        "firstName": "Test",
        "lastName": "User",
        "email": "test1@example.com",
        "password": "secure123",
        "phone": "123456789",
        "userStatus": 1
    }
    r = requests.post(f"{BASE_URL}/user", json=payload)
    assert r.status_code == 200
    get_r = requests.get(f"{BASE_URL}/user/testuser1")
    assert get_r.status_code == 200
    assert get_r.json()["email"] == "test1@example.com"
    requests.delete(f"{BASE_URL}/user/testuser1")


@pytest.mark.xfail(reason="Bug: Creating a user without a username returns 200 instead of 400. See Issue #3")
def test_create_user_without_username():
    """TC-09: Creating a user without a required username field."""
    payload = {
        "id": 30002,
        "firstName": "NoName",
        "lastName": "User",
        "email": "noname@example.com",
        "password": "12345",
        "phone": "123456789",
        "userStatus": 0
    }
    r = requests.post(f"{BASE_URL}/user", json=payload)
    assert r.status_code == 400, f"Expected 400, received {r.status_code}"