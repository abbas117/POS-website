from selenium.webdriver.common.by import By
from base.base_class import BaseClass

class CartPage(BaseClass):

    subtotal_locator = (By.XPATH, "//div[contains(text(),'Subtotal')]/following-sibling::div")
    checkout_btn = (By.XPATH, "//button[contains(text(),'PROCEED TO CHECKOUT')]")

    def get_subtotal(self):
        return self.get_text(self.subtotal_locator)

    def proceed_to_checkout(self):
        self.click(self.checkout_btn)
