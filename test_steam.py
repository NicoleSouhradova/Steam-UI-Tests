from playwright.sync_api import Page, expect
import re

def test_hover_store(page: Page):     
    page.goto('https://store.steampowered.com/')

    store = page.locator('a.menuitem.supernav[href*="global-header"]')
    store.hover()

    submenu = page.get_by_label('Global Menu').locator('.submenu_Store')
    expect(submenu).to_be_visible()



def test_text_input(page: Page):
    page.goto('https://store.steampowered.com/')

    text_input = page.locator('input[name="term"]')
    text_input.fill('Mass Effect')

    button = page.locator('form[role="search"] button[type="submit"]')
    button.click()

    assert 'term=Mass+Effect' in page.url



def test_page_change_language(page: Page):
    page.goto('https://store.steampowered.com/')
    expect(page.locator('html')).to_have_attribute("lang", "en")

    button1 = page.locator('#language_pulldown')
    button1.click()
    submenu = page.locator('div.popup_body.popup_menu')
    expect(submenu).to_be_visible()

    button2 = page.locator('a.popup_menu_item.tight[href*="czech"]')
    button2.click()
    page.wait_for_load_state("networkidle")
    expect(page.locator('html')).to_have_attribute("lang", "cs")



def test_accept_cookies(page: Page):
    page.goto('https://store.steampowered.com/')
    
    cookie_button = page.locator('#acceptAllButton')
    cookie_button.click()

    cookie_window = page.locator('#cookiePrefPopup')
    expect(cookie_window).to_be_hidden()



def test_qr_code_refresh(page: Page):
    page.goto('https://store.steampowered.com/')
    sign_in_button = page.locator('a.global_action_link[href*="login"]')
    sign_in_button.click()

    qr_code = page.locator('img._5S5WqZhvbmRD1cHQT8P-l')
    old_qr_code_src = qr_code.get_attribute('src')
    expect(qr_code).not_to_have_attribute('src', re.compile(re.escape(old_qr_code_src)), timeout=30000)