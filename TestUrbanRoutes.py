import data
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from UrbanRoutesPage import UrbanRoutesPage, retrieve_phone_code
from selenium.webdriver.common.keys import Keys

class TestUrbanRoutes:


    def setup_method(self):
        options = Options()
        options.set_capability("goog:loggingPrefs",{'performance':'ALL'})
        self.driver = webdriver.Chrome(service=Service(), options=options)
        self.driver.get(data.urban_routes_url)
        self.routes_page = UrbanRoutesPage(self.driver)

    def test_1_set_route(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        assert self.routes_page.get_from() == address_from
        assert self.routes_page.get_to() == address_to

    def test_2_select_comfort_tariff(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        assert self.routes_page.get_comfort_selected().is_displayed()

    def test_3_add_phone_number(self):
        address_from = data.address_from
        address_to = data.address_to
        phone_number = data.phone_number
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_phone_button()
        self.routes_page.set_add_phone_number()
        self.routes_page.click_next_button()

        code = retrieve_phone_code(self.driver)

        self.routes_page.set_enter_the_code(code)
        self.routes_page.click_confirm_button()
        assert self.routes_page.get_phone_number_text() == data.phone_number

    def test_4_add_card_number(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_payment_method()
        self.routes_page.click_button_add_card_number()
        self.routes_page.set_add_card_number()
        self.routes_page.set_add_card_code()
        self.routes_page.click_add_card_button()

        assert self.routes_page.get_card_added_check().is_displayed()

        self.routes_page.click_close_payment_modal()


    def test_5_message_for_driver(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.set_message_for_driver()
        assert self.routes_page.get_assert_message_for_driver() == data.message_for_driver


    def test_6_add_blanket_and_scarves(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_blanket_and_tissues_switch()
        assert self.routes_page.get_blanket_and_tissues_selected()

    def test_7_order_two_ice_creams(self):
        address_from = data.address_from
        address_to = data.address_to
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_ice_cream_plus()
        assert self.routes_page.get_ice_cream_quantity() == "2"


    def test_8_modal_for_searching(self):
        address_from = data.address_from
        address_to = data.address_to
        phone_number = data.phone_number
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_phone_button()
        self.routes_page.set_add_phone_number()
        self.routes_page.click_next_button()

        code = retrieve_phone_code(self.driver)

        self.routes_page.set_enter_the_code(code)

        self.routes_page.click_confirm_button()
        self.routes_page.wait_overlay_to_disappear()
        self.routes_page.click_payment_method()
        self.routes_page.click_button_add_card_number()
        self.routes_page.set_add_card_number()
        self.routes_page.set_add_card_code()
        self.routes_page.click_add_card_button()
        self.routes_page.click_close_payment_modal()
        self.routes_page.set_message_for_driver()
        self.routes_page.click_blanket_and_tissues_switch()
        self.routes_page.click_ice_cream_plus()
        self.routes_page.click_end_request_taxi_button()
        assert self.routes_page.wait_for_driver_info().is_displayed()


    def test_9_wait_for_the_waiting_period_to_elapse(self):
        address_from = data.address_from
        address_to = data.address_to
        phone_number = data.phone_number
        self.routes_page.set_route(address_from, address_to)
        self.routes_page.click_request_taxi_button()
        self.routes_page.click_comfort_icon()
        self.routes_page.click_phone_button()
        self.routes_page.set_add_phone_number()
        self.routes_page.click_next_button()

        code = retrieve_phone_code(self.driver)

        self.routes_page.set_enter_the_code(code)

        self.routes_page.click_confirm_button()
        self.routes_page.wait_overlay_to_disappear()
        self.routes_page.click_payment_method()
        self.routes_page.click_button_add_card_number()
        self.routes_page.set_add_card_number()
        self.routes_page.set_add_card_code()
        self.routes_page.click_add_card_button()
        self.routes_page.click_close_payment_modal()
        self.routes_page.set_message_for_driver()
        self.routes_page.click_blanket_and_tissues_switch()
        self.routes_page.click_ice_cream_plus()
        self.routes_page.click_end_request_taxi_button()
        self.routes_page.wait_for_driver_arrival_message()
        assert "El conductor llegará en" in self.routes_page.get_driver_arrival_message()

    def teardown_method(self):
        self.driver.quit()