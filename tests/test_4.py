from pages.CartPage import CartPage


class Test4:

    def test_add_product_to_cart(self, login_sauce_demo):
        login_page, products_page = login_sauce_demo
        product_name = products_page.add_product_to_cart()
        assert products_page.get_shopping_cart_badge() == '1','Wrong badge in cart'

        products_page.open_shopping_cart()
        cart_page = CartPage(driver=products_page.driver)
        assert cart_page.is_url_cart(), 'Not Cart URL'
        assert cart_page.has_your_cart_title(), 'Invalid title in cart'
        assert cart_page.get_first_product_name() == product_name, 'Invalid product name'