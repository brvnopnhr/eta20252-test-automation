
class Test_7:

    def test_filter_price_low_to_high(self, login_sauce_demo):
        login_page, products_page = login_sauce_demo
        products_page.filter_products(option='Price (low to high)')
        assert products_page.check_order_low_to_high(), 'Order not in low to high'