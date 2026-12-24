from .base_page import BasePage
from .locators import LoginPageLocators, BasePageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage(BasePage):
    def register_new_user(self, email, password):
        self.browser.find_element(*LoginPageLocators.REGISTER_EMAIL_INPUT).send_keys(email)
        self.browser.find_element(*LoginPageLocators.REGISTER_PASSWORD_INPUT).send_keys(password)
        self.browser.find_element(*LoginPageLocators.REGISTER_PASSWORD_CONFIRM_INPUT).send_keys(password)
        self.browser.find_element(*LoginPageLocators.REGISTER_BUTTON).click()
        WebDriverWait(self.browser, 10).until(
        EC.presence_of_element_located(BasePageLocators.USER_ICON)
        )
        
            
    def should_be_login_page(self):
        self.should_be_login_url()
        self.should_be_login_form()
        self.should_be_register_form()

    def should_be_login_url(self):
        assert "login" in self.browser.current_url, \
            f"Expected 'login' in URL, got {self.browser.current_url}"


    def should_be_login_form(self):
        self.is_element_present(*LoginPageLocators.LOGIN_FORM), 'Login form is not presented'
        assert True

    def should_be_register_form(self):
        self.is_element_present(*LoginPageLocators.REGISTER_FORM), 'Register form is not presented'
        assert True