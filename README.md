# Petstore Full-Cycle QA Showcase

A demonstration project for ensuring the quality of the Petstore REST API (Swagger).

Includes manual testing and automation in Python.

[![CI](https://github.com/your-login/petstore-qa-showcase/actions/workflows/tests.yml/badge.svg)](https://github.com/your-login/petstore-qa-showcase/actions)
[![Allure Report](https://img.shields.io/badge/Allure-Report-blue)](https://your-login.github.io/petstore-qa-showcase)

---

## Test Object

- **API:** `https://petstore.swagger.io/v2`
- **Entities:** `pet`, `store`, `user`
- **Specification:** Swagger 2.0

---

## Manual Testing

- [Test Plan]([manual/test-plan.md](https://github.com/Bohdan-Borysenko/petstore-qa-showcase/blob/main/manual/test-plan.md%20))
- [Test Cases]([manual/test-cases.md](https://github.com/Bohdan-Borysenko/petstore-qa-showcase/blob/main/manual/test-cases.md%20))
- [Find Bugs](https://github.com/your-login/petstore-qa-showcase/issues?q=label%3Abug)

**What was checked:**
- Correctness of CRUD operations
- Contract compliance (response codes, JSON structure)
- Negative scenarios (missing required fields, non-existent resources)

**5 bugs** related to validation, business logic, and REST semantics violations were identified.

Each bug is tracked by an automated test with the `xfail` marker.

---

## ⚙️ Automation

**Technology stack:**
- Python 3.12
- Pytest
- Requests (for API tests)
- Playwright (for UI tests, optional)
- GitHub Actions (CI/CD)
- Allure (reporting)

**Automated test structure:**
```
automation/
├── api/
│ ├── test_pet_api.py # Positive + Negative Tests of Pet Entity
│ ├── test_store_api.py # Store Entity Tests (Orders)
│ └── test_user_api.py # User Entity Tests
├── conftest.py
└── pytest.ini
```

**Coverage:**
- `pet`: create, get, update, delete, search by status, create without name (bug)
- `store`: create order, order with non-existent pet (bug), get non-existent order (bug)
- `user`: create, create without username (bug), update non-existent user (bug)

Known bugs are marked with `@pytest.mark.xfail(reason="...")` and do not break the overall test run.

When the bug is fixed, the test will automatically report an unexpected pass (`XPASS`).

---
