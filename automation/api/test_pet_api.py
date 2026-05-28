import requests
import pytest

BASE_URL = "https://petstore.swagger.io/v2"

@pytest.fixture
def create_pet():
    """Фикстура создаёт питомца и возвращает его ID, после теста удаляет."""
    payload = {
        "id": 12345,
        "name": "Doggo",
        "status": "available"
    }
    resp = requests.post(f"{BASE_URL}/pet", json=payload)
    assert resp.status_code == 200
    pet_id = resp.json()["id"]
    yield pet_id
    # teardown
    requests.delete(f"{BASE_URL}/pet/{pet_id}")

def test_create_pet():
    """TC-01: Создание питомца с валидными данными."""
    payload = {"id": 99999, "name": "Fluffy", "status": "sold"}
    r = requests.post(f"{BASE_URL}/pet", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert data["name"] == "Fluffy"
    assert data["status"] == "sold"
    # Очистка
    requests.delete(f"{BASE_URL}/pet/{data['id']}")

def test_get_pet_by_id(create_pet):
    """TC-02: Получение питомца по ID."""
    pet_id = create_pet
    r = requests.get(f"{BASE_URL}/pet/{pet_id}")
    assert r.status_code == 200
    assert r.json()["name"] == "Doggo"

def test_find_by_status():
    """TC-03: Поиск питомцев по статусу 'available'."""
    # Сначала создадим питомца, чтобы в списке точно кто-то был
    payload = {"id": 88888, "name": "StatusTest", "status": "available"}
    requests.post(f"{BASE_URL}/pet", json=payload)
    r = requests.get(f"{BASE_URL}/pet/findByStatus", params={"status": "available"})
    assert r.status_code == 200
    pets = r.json()
    assert len(pets) > 0
    for pet in pets:
        assert pet["status"] == "available"
    requests.delete(f"{BASE_URL}/pet/88888")

def test_update_pet(create_pet):
    """TC-04: Обновление имени питомца."""
    pet_id = create_pet
    # Получим текущего, изменим имя и отправим
    current = requests.get(f"{BASE_URL}/pet/{pet_id}").json()
    current["name"] = "UpdatedName"
    r = requests.put(f"{BASE_URL}/pet", json=current)
    assert r.status_code == 200
    # Проверим, что имя обновилось
    get_r = requests.get(f"{BASE_URL}/pet/{pet_id}")
    assert get_r.json()["name"] == "UpdatedName"

def test_delete_pet(create_pet):
    """TC-05: Удаление питомца."""
    pet_id = create_pet
    del_r = requests.delete(f"{BASE_URL}/pet/{pet_id}")
    assert del_r.status_code == 200
    get_r = requests.get(f"{BASE_URL}/pet/{pet_id}")
    assert get_r.status_code == 404

@pytest.mark.xfail(reason="Bug: The server returns a 200 instead of a 405 when creating an unnamed pet. See Issue #1")
def test_create_pet_without_name():
    payload = {"id": 55555, "status": "available"}
    r = requests.post(f"{BASE_URL}/pet", json=payload)
    assert r.status_code == 405, f"Expected 405, received {r.status_code}"


    