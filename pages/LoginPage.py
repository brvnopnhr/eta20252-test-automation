from selenium.webdriver.common.by import By
from pages.BasePage import BasePage

class LoginPage(BasePage):
    url_login = 'https://www.saucedemo.com/'
    login_button = (By.ID, 'login-button')
    error_message = (By.CSS_SELECTOR, '.error-message-container')
    username_field = (By.ID, 'user-name')
    password_field = (By.ID, 'password')

    def __init__(self,selected_browser):
        super(LoginPage,self).__init__(driver=None, browser=selected_browser)

    def open_login_page(self):
        self.driver.get(self.url_login)

    def click_login_button(self):
        self.driver.find_element(*self.login_button).click()

    def is_url_login(self):
        return self.is_url(self.url_login)

    def has_username_error_message(self):
        return self.driver.find_element(*self.error_message).text == 'Epic sadface: Username is required'

    def perform_login(self, username='standard_user', password='secret_sauce'):
        self.driver.find_element(*self.username_field).send_keys(username)
        self.driver.find_element(*self.password_field).send_keys(password)
        self.click_login_button()

    #def is_url_products(self):
    #   return self.driver.find_element(*self.url_login).is_displayed()
