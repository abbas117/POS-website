import pytest
from pages.store_page import StorePage
from pages.menu_page import MenuPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.order_success_page import OrderSuccessPage

@pytest.mark.usefixtures("setup")
class Test_Place_Order:

    def test_pickup_order(self):
        store = StorePage(self.driver)
        menu = MenuPage(self.driver)
        cart = CartPage(self.driver)
        checkout = CheckoutPage(self.driver)
        success = OrderSuccessPage(self.driver)

        store.search_store()
        store.select_store()

        menu.click_pizza_tab()
        menu.add_pizza_to_cart()
        menu.open_cart()

        subtotal = cart.get_subtotal()
        print("Subtotal:", subtotal)

        cart.proceed_to_checkout()

        checkout.enter_contact_details()
        checkout.select_pickup()
        checkout.place_order()

        success.verify_order_success()
        success.track_order()
