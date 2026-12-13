import pytest
from playwright.sync_api import Page


@pytest.fixture
def steam_page(page: Page):
    """Opens the Steam Store homepage before each test."""
    page.goto('https://store.steampowered.com/')
    return page