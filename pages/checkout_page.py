from selenium.webdriver.common.by import By
from base.base_class import BaseClass

class CheckoutPage(BaseClass):

    fname = (By.XPATH, "//input[@placeholder='First Name']")
    lname = (By.XPATH, "//input[@placeholder='Last Name']")
    email = (By.XPATH, "//input[@placeholder='Email Address']")
    phone = (By.XPATH, "//input[@placeholder='Phone Number']")
    continue_btn = (By.XPATH, "//button[contains(text(),'CONTINUE')]")

    pickup = (By.XPATH, "//div[normalize-space()='Pick Up']")
    place_order = (By.XPATH, "//button[contains(text(),'PLACE ORDER')]")

    def enter_contact_details(self):
        self.send_keys(self.fname, "Abbas")
        self.send_keys(self.lname, "Hastree")
        self.send_keys(self.email, "Abbas@gmail.com")
        self.send_keys(self.phone, "7417184760")
        self.click(self.continue_btn)

    def select_pickup(self):
        self.click(self.pickup)
        self.click(self.continue_btn)

    def place_order(self):
        self.click(self.place_order)
