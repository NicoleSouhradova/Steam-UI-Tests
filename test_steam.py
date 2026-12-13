from playwright.sync_api import Page, expect


def test_hover_store(steam_page: Page):
    store_menu = steam_page.locator('a.menuitem.supernav[href*="global-header"]')
    store_menu.hover()

    store_submenu = steam_page.get_by_label('Global Menu').locator('.submenu_Store')
    expect(store_submenu).to_be_visible()


def test_text_input(steam_page: Page):
    search_input = steam_page.locator('input[name="term"]')
    search_input.fill('Mass Effect')

    search_button = steam_page.locator('form[role="search"] button[type="submit"]')
    search_button.click()

    assert 'term=Mass+Effect' in steam_page.url


def test_page_change_language(steam_page: Page):
    expect(steam_page.locator('html')).to_have_attribute("lang", "en")

    language_button = steam_page.locator('#language_pulldown')
    language_button.click()

    language_submenu = steam_page.locator('div.popup_body.popup_menu')
    expect(language_submenu).to_be_visible()

    czech_option = steam_page.locator('a.popup_menu_item.tight[href*="czech"]')
    czech_option.click()

    expect(steam_page.locator('html')).to_have_attribute("lang", "cs")


def test_accept_cookies(steam_page: Page):
    cookie_button = steam_page.locator('#acceptAllButton')
    cookie_button.click()

    cookie_window = steam_page.locator('#cookiePrefPopup')
    expect(cookie_window).to_be_hidden()


def test_qr_code_refresh(steam_page: Page):
    sign_in_button = steam_page.locator('a.global_action_link[href*="login"]')
    sign_in_button.click()

    qr_code = steam_page.locator('div[style*="--qr-bright-color"] img')
    expect(qr_code).to_be_visible()

    old_qr_code_src = qr_code.get_attribute('src')
    assert old_qr_code_src

    expect(qr_code).not_to_have_attribute('src', old_qr_code_src, timeout=35000)

    new_qr_code_src = qr_code.get_attribute('src')
    assert new_qr_code_src and new_qr_code_src != old_qr_code_src