import pytest

class Test1:

    #@pytest.mark.parametrize('all_browsers', ['chrome', 'firefox','edge'])
    def test_click_login(self, open_browser):
        #login_page = run_all_browsers
        login_page = open_browser
        login_page.open_login_page()
        login_page.click_login_button()

        assert login_page.is_url_login(), 'Page not found'
        assert login_page.has_username_error_message(), 'Page not found'
