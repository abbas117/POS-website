from selenium.webdriver.common.by import By
from base.base_class import BaseClass

class MenuPage(BaseClass):

    pizza_tab = (By.XPATH, "//button[normalize-space()='PIZZA']")
    quick_add_btn = (By.XPATH, "(//button[normalize-space()='QUICK ADD'])[1]")
    cart_btn = (By.XPATH, "//button[contains(@class,'Cart')]")

    def click_pizza_tab(self):
        self.click(self.pizza_tab)

    def add_pizza_to_cart(self):
        self.click(self.quick_add_btn)

    def open_cart(self):
        self.click(self.cart_btn)
