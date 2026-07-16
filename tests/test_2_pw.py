from time import sleep

from playwright.sync_api import Page, expect


class Test2Pw:

    def test_efetuar_login(self, page: Page):
        page.goto("https://www.saucedemo.com/")
        page.locator("#user-name").fill("standard_user")
        page.locator("#password").fill("secret_sauce")
        page.locator("#login-button").click()
       # assert page.locator('.title').text_content() == 'Products', 'Login failed'

        expect(page.locator('.title')).to_have_text('Products')
        expect(page).to_have_url('https://www.saucedemo.com/inventory.html')