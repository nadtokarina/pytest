from .base_page import BasePage
from .locators import ProductPageLocators


class ProductPage(BasePage):
    def add_product_to_cart(self):
        add_to_cart_button = self.browser.find_element(*ProductPageLocators.ADD_TO_CART_BUTTON)
        add_to_cart_button.click()
        self.solve_quiz_and_get_code()
        
    def should_be_added_item_alert(self):
        add_item_alert = self.browser.find_element(*ProductPageLocators.ADDED_ITEM_ALERT)
        product_title = self.browser.find_element(*ProductPageLocators.PRODUCT_TITLE)

        alert_text = add_item_alert.text.strip()
        title_text = product_title.text.strip()

        assert title_text == alert_text, f"Название товара '{title_text}' не найдено в сообщении '{alert_text}'"


    def should_be_item_price_alert(self):
        item_price_alert = self.browser.find_element(*ProductPageLocators.ADDED_ITEM_PRICE_ALERT)
        product_price = self.browser.find_element(*ProductPageLocators.PRODUCT_PRICE)
        
        item_price_alert_text = item_price_alert.text.strip()
        item_price_text = product_price.text.strip()
        
        assert item_price_text == item_price_alert_text, f"Цена товара '{item_price_text}' не найдена в сообщении '{item_price_alert_text}'"
        
    def should_not_be_success_message(self):
        assert self.is_not_element_present(*ProductPageLocators.ADDED_ITEM_ALERT), \
            "Success message is presented, but should not be"
            
    def should_success_message_was_disappeared(self):
        assert self.is_disappeared(*ProductPageLocators.ADDED_ITEM_ALERT), \
            'Success mesage was not disappeared'