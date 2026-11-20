import data
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.keys import Keys



# no modificar
def retrieve_phone_code(driver) -> str:
    """Este código devuelve un número de confirmación de teléfono y lo devuelve como un string.
    Utilízalo cuando la aplicación espere el código de confirmación para pasarlo a tus pruebas.
    El código de confirmación del teléfono solo se puede obtener después de haberlo solicitado en la aplicación."""

    import json
    import time
    from selenium.common import WebDriverException
    code = None
    for i in range(10):
        try:
            logs = [log["message"] for log in driver.get_log('performance') if log.get("message")
                    and 'api/v1/number?number' in log.get("message")]
            for log in reversed(logs):
                message_data = json.loads(log)["message"]
                body = driver.execute_cdp_cmd('Network.getResponseBody',
                                              {'requestId': message_data["params"]["requestId"]})
                code = ''.join([x for x in body['body'] if x.isdigit()])
        except WebDriverException:
            time.sleep(5)
            continue
        if not code:
            raise Exception("No se encontró el código de confirmación del teléfono.\n"
                            "Utiliza 'retrieve_phone_code' solo después de haber solicitado el código en tu aplicación.")
        return code


class UrbanRoutesPage:
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')
    request_taxi_button = (By.CSS_SELECTOR, '.button.round')
    comfort_icon = (By.XPATH, '//div[@class="tcard-title" and text()="Comfort"]')
    phone_button = (By.XPATH, '//div[contains(@class, "np-text")]')
    add_phone_number = (By.ID, 'phone')
    next_button = (By.XPATH, '//button[@type="submit" and text()="Siguiente"]')
    enter_the_code = (By.ID, 'code')
    confirm_button = (By.XPATH, '//button[@type="submit" and text()="Confirmar"]')
    payment_method = (By.XPATH, '//div[@class="pp-button filled" and .//div[text()="Método de pago"]]')
    button_add_card_number = (By.XPATH, '//div[@class="pp-title" and text()="Agregar tarjeta"]')
    card_number = (By.ID, 'number')
    card_code = (By.CSS_SELECTOR, "input.card-input#code")
    add_card_button = (By.XPATH, '//button[@type="submit" and text()="Agregar"]')
    close_payment_modal = (By.XPATH,'//div[contains(@class,"payment-picker") and contains(@class,"open")'
                                    ']//div[contains(@class,"section active")]/button[contains(@class,"close-button")]')
    message_for_driver = (By.ID, "comment")
    add_blanket_and_scarves =(By.XPATH,'//div[contains(@class,"r-sw-container")][.//div[text()="Manta y pañuelos"]'
                                       ']//input[@type="checkbox"]')
    blanket_and_tissues_switch = (By.XPATH, '//div[@class="r-sw-label" and normalize-space()="Manta y pañuelos"]'
                                            '/following-sibling::div[contains(@class,"r-sw")'
                                            ']//span[@class="slider round"]')
    ice_cream_plus = (By.XPATH,'//div[@class="r-counter-container"][.//div[@class="r-counter-label" and text()'
                               '="Helado"]]//div[@class="counter-plus"]')
    end_request_taxi_button = (By.CSS_SELECTOR, "button.smart-button")
    driver_info_modal = (By.CSS_SELECTOR, "div.order.shown")
    comfort_selected = (By.XPATH,'//div[@class="tcard active"][.//div[@class="tcard-title" and text()="Comfort"]]')
    card_added_check = (By.CSS_SELECTOR, "span.checkmark")
    driver_arrival_message = (
        By.XPATH,
        '//div[@class="order-header-content"]/div[@class="order-header-title" and contains(text(), "El conductor llegará en")]'
    )


    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 180)

    def set_from(self, from_address):
        self.wait.until(
         EC.visibility_of_element_located(self.from_field)
         ).send_keys(from_address)

    def set_to(self, to_address):
        self.wait.until(
        EC.visibility_of_element_located(self.to_field)
        ).send_keys(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def set_route(self, address_from, address_to):
        self.set_from(address_from)
        self.set_to(address_to)

    def get_request_taxi_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.request_taxi_button)
        )

    def click_request_taxi_button(self):
        self.get_request_taxi_button().click()

    def get_comfort_icon(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.comfort_icon)
        )

    def click_comfort_icon(self):
        self.get_comfort_icon().click()

    def get_phone_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.phone_button)
        )

    def click_phone_button(self):
        self.get_phone_button().click()

    def get_add_phone_number(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.add_phone_number)
        )

    def set_add_phone_number(self):
        self.get_add_phone_number().send_keys(data.phone_number)

    def get_next_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.next_button)
        )

    def click_next_button(self):
        self.get_next_button().click()

    def get_enter_the_code(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.enter_the_code)
        )

    def set_enter_the_code(self, code):
        self.get_enter_the_code().send_keys(code)

    def get_confirm_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.confirm_button)
        )

    def click_confirm_button(self):
        self.get_confirm_button().click()

    def wait_overlay_to_disappear(self):
        self.wait.until(
            EC.invisibility_of_element_located(
                (By.CLASS_NAME, "overlay")
            )
        )

    def get_payment_method(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.payment_method)
        )

    def click_payment_method(self):
        self.get_payment_method().click()

    def get_button_add_card_number(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.button_add_card_number)
        )

    def click_button_add_card_number(self):
        self.get_button_add_card_number().click()

    def get_card_number(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.card_number)
        )

    def set_add_card_number(self):
        self.get_card_number().send_keys(data.card_number)

    def get_card_code(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.card_code)
        )

    def set_add_card_code(self):
        self.get_card_code().send_keys(data.card_code)
        self.get_card_code().send_keys(Keys.TAB)

    def get_add_card_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.add_card_button)
        )

    def click_add_card_button(self):
        self.get_add_card_button().click()

    def get_close_pay_method(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.close_payment_modal)
        )

    def click_close_payment_modal(self):
        self.get_close_pay_method().click()

    def get_message_for_driver(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.message_for_driver)
        )

    def set_message_for_driver(self):
        self.get_message_for_driver().send_keys(data.message_for_driver)

    def get_blanket_and_tissues_switch(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.blanket_and_tissues_switch)
        )

    def click_blanket_and_tissues_switch(self):
        self.get_blanket_and_tissues_switch().click()

    def get_ice_cream_plus(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.ice_cream_plus)
        )

    def click_ice_cream_plus(self):
        self.get_ice_cream_plus().click()
        self.get_ice_cream_plus().click()

    def get_end_request_taxi_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.end_request_taxi_button)
        )

    def click_end_request_taxi_button(self):
        self.get_end_request_taxi_button().click()

    def wait_for_driver_info(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.driver_info_modal)
        )

    def get_comfort_selected(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.comfort_selected)
        )

    def get_phone_number_text(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.phone_button)
        ).text

    def get_card_added_check(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.card_added_check)
        )

    def get_assert_message_for_driver(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.message_for_driver)
        ).get_attribute("value")

    def get_blanket_and_tissues_selected(self):
        return self.wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, "input.switch-input")
            )
        ).is_selected()

    def get_ice_cream_quantity(self):
        return self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH,
                 '//div[@class="r-counter-container"][.//div[@class="r-counter-label" and text()="Helado"]]//div[@class="counter-value"]')
            )
        ).text

    def wait_for_driver_arrival_message(self):
        return self.wait.until(
            EC.text_to_be_present_in_element(
                self.driver_arrival_message,
                "El conductor llegará en"
            )
        )

    def get_driver_arrival_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(
                self.driver_arrival_message
            )
        ).text