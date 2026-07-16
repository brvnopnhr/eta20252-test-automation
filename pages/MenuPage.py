from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import  expected_conditions

from pages.BasePage import BasePage


class MenuPage(BasePage):

    menu = (By.CSS_SELECTOR, '.bm-burger-button')
    close_menu_element = (By.ID, 'react-burger-cross-btn')
    logout_link = (By.ID, 'logout_sidebar_link')
    home_page_url = 'https://www.saucedemo.com/'

    def __init__(self, driver):
        super(MenuPage, self).__init__(driver)

    def open_menu(self):
        self.driver.find_element(*self.menu).click()

    def is_menu_open(self):
        element = WebDriverWait(self.driver, 5).until(
            expected_conditions.visibility_of_element_located(self.close_menu_element)
        )
        return element.is_displayed()

    def perform_logout(self):
        self.driver.find_element(*self.logout_link).click()

    def is_logout_performed(self):
        return self.driver.current_url == self.home_page_url