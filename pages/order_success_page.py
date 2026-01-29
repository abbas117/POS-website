from selenium.webdriver.common.by import By
from base.base_class import BaseClass

class OrderSuccessPage(BaseClass):

    success_text = (By.XPATH, "//h2[contains(text(),'ORDER PLACED SUCCESSFULLY')]")
    track_order_btn = (By.XPATH, "//button[contains(text(),'TRACK ORDER')]")

    def verify_order_success(self):
        self.wait_visible(self.success_text)

    def track_order(self):
        self.click(self.track_order_btn)
