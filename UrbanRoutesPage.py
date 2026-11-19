import data
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service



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
    add_card_number = (By.CSS_SELECTOR, '.pp.row.disebled')
    card_number = (By.ID, 'number')
    card_code = (By.ID, 'code')
    add_button = (By.XPATH, '//div[@class="pp-text" and text()="Método de pago"]/..')
   # message_for_driver =
    #add_blanket_and_scarves =
    #order_two_ice_creams =
    #modal_for_searching =



    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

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
            EC.element_to_be_clickable(self.request_taxi_button))

    def click_request_taxi_button(self):
        self.get_request_taxi_button().click()

    def get_comfort_icon(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.comfort_icon))

    def click_comfort_icon(self):
        self.get_comfort_icon().click()

    def get_phone_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.phone_button))

    def click_phone_button(self):
        self.get_phone_button().click()

    def get_add_phone_number(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.add_phone_number))

    def set_add_phone_number(self):
        self.get_add_phone_number().send_keys(data.phone_number)

    def get_next_button(self):
        return self.wait.until(
            EC.element_to_be_clickable(self.next_button))

    def click_next_button(self):
        self.get_next_button().click()

    def get_enter_the_code(self):
        return self.wait.until(EC.element_located_to_be_selected(self.enter_the_code))

    def set_enter_the_code(self):
        self.get_enter_the_code().send_keys(retrieve_phone_code)

    def get_confirm_button(self):
        return self.wait.until(EC.element_to_be_clickable(self.confirm_button))

    def click_confirm_button(self):
        self.get_confirm_button().click()

    def get_payment_method(self):
        return self.wait.until(EC.element_to_be_clickable(self.payment_method))

    def click_payment_method(self):
        self.get_payment_method().click()

    def click_add_card_number(self):
        return self.wait.until(EC.element_to_be_clickable(self.add_card_number))

    def keys_tab(self):
        self.payment_method().send_keys(keys.tab)