from pages.MenuPage import MenuPage

class Test3:

    def test_logout(self, login_sauce_demo):

        login_page, products_page = login_sauce_demo
        menu_page = MenuPage(login_page.driver)

        menu_page.open_menu()
        assert menu_page.is_menu_open(), 'Menu not displayed'

        menu_page.perform_logout()
        assert menu_page.is_logout_performed(), 'Logout not performed'