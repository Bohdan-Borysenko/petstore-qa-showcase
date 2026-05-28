from playwright.sync_api import Page

def test_create_pet_via_ui(page: Page):
    page.goto("https://petstore.swagger.io/")