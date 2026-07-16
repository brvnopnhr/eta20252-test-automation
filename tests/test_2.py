import pytest

from pages.ProductsPage import ProductsPage

class Test2:

    #@pytest.mark.parametrize('all_browsers', ['chrome', 'firefox','edge'])
    def test_login_success(self, open_browser):
        #login_page = run_all_browsers
        login_page = open_browser
        login_page.perform_login()

        products_page = ProductsPage(login_page.driver)

        assert products_page.is_url_products(), 'Product list not displayed'
        assert products_page.has_products_title(), 'Product list not displayed'
        assert products_page.has_inventory_list(), 'Inventory list not displayed'
