from selenium.webdriver.common.by import By
from base.base_class import BaseClass

class StorePage(BaseClass):

    search_locator = (By.XPATH, "//input[@placeholder='Search by city or address']")
    select_store_btn = (By.XPATH, "//button[normalize-space()='SELECT STORE']")

    def search_store(self):
        self.send_keys(self.search_locator, "Red")

    def select_store(self):
        self.click(self.select_store_btn)
