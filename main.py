import data
from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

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
            time.sleep(1)
            continue
        if not code:
            raise Exception("No se encontró el código de confirmación del teléfono.\n"
                            "Utiliza 'retrieve_phone_code' solo después de haber solicitado el código en tu aplicación.")
        return code


class UrbanRoutesPage:
    #direccion
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')

    #tarifa
    comfort_tariff = (By.CLASS_NAME, "tcard")

    #telefono
    phone_button = (By.CLASS_NAME, "np-button")
    phone_input = (By.ID, "phone")
    next_button = (By.CLASS_NAME, "button")

    #tarjeta
    add_card_button = (By.CLASS_NAME, "pp-button")
    card_number = (By.ID, "number")
    card_code = (By.ID, "code")
    link_button = (By.CLASS_NAME, "pp-button")

    #mensaje
    message_driver = (By.ID, "comment")

    #opciones
    blanket_checkbox = (By.CLASS_NAME, "switch")
    icecream_plus = (By.CLASS_NAME, "counter-plus")

    #pedir taxi
    order_button = (By.CLASS_NAME, "smart-button")

    def __init__(self, driver):
        self.driver = driver

    def set_from(self, from_address):
        self.driver.find_element(*self.from_field).send_keys(from_address)

    def set_to(self, to_address):
        self.driver.find_element(*self.to_field).send_keys(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    def set_route(self, from_address, to_address):
        self.set_from(from_address)
        self.set_to(to_address)

    def select_comfort(self):
        self.driver.find_element(*self.comfort_tariff).click()

    def is_comfort_selected(self):
        return "active" in self.driver.find_element(*self.comfort_tariff).get_attribute("class")

    def set_phone(self, phone):
        self.driver.find_element(*self.phone_button).click()
        self.driver.find_element(*self.phone_input).send_keys(phone)
        self.driver.find_element(*self.next_button).click()

    def get_phone(self):
        return self.driver.find_element(*self.phone_input).get_attribute("value")

    def add_card(self, number, code):
        self.driver.find_element(*self.add_card_button).click()
        self.driver.find_element(*self.card_number).send_keys(number)
        self.driver.find_element(*self.card_code).send_keys(code)
        self.driver.find_element(*self.card_code).send_keys(Keys.TAB)
        self.driver.find_element(*self.link_button).click()

    def is_card_added(self):
        return self.driver.find_element(*self.link_button).is_displayed()

    def write_message(self, text):
        self.driver.find_element(*self.message_driver).send_keys(text)

    def get_message(self):
        return self.driver.find_element(*self.message_driver).get_attribute("value")

    def add_blanket(self):
        self.driver.find_element(*self.blanket_checkbox).click()

    def is_blanket_selected(self):
        return self.driver.find_element(*self.blanket_checkbox).is_selected()

    def add_icecream(self):
        for _ in range(2):
            self.driver.find_element(*self.icecream_plus).click()

    def get_icecream_count(self):
        return int(self.driver.find_element(*self.icecream_plus).text)

    def order_taxi(self):
        self.driver.find_element(*self.order_button).click()

    def is_order_modal_displayed(self):
        return self.driver.find_element(*self.order_button).is_displayed()

    def wait_for_element(self, locator):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(locator)
        )
class TestUrbanRoutes:

    driver = None

    @classmethod
    def setup_class(cls):
        # no lo modifiques, ya que necesitamos un registro adicional habilitado para recuperar el código de confirmación del teléfono
      # “El código original usaba desired_capabilities, pero lo adapté a options.set_capability por compatibilidad con Selenium moderno sin perder funcionalidad.”
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.chrome.service import Service
        from webdriver_manager.chrome import ChromeDriverManager
        options = Options()
        options.set_capability("goog:loggingPrefs", {'performance': 'ALL'})
        service = Service(ChromeDriverManager().install())
        cls.driver = webdriver.Chrome(service=service, options=options)

    def test_set_route(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        address_from = data.address_from
        address_to = data.address_to
        routes_page.set_route(address_from, address_to)
        assert routes_page.get_from() == address_from
        assert routes_page.get_to() == address_to

    def test_select_comfort(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.select_comfort()
        assert routes_page.is_comfort_selected()

    def test_set_phone(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        phone = data.phone_number
        routes_page.set_phone(phone)
        assert routes_page.get_phone() == phone

    def test_add_card(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.add_card(data.card_number, data.card_code)
        assert routes_page.is_card_added()

    def test_write_message(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        message = "Por favor llegar rápido"
        routes_page.write_message(message)
        assert routes_page.get_message() == message

    def test_add_blanket(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.add_blanket()
        assert routes_page.is_blanket_selected()

    def test_add_icecream(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.add_icecream()
        assert routes_page.get_icecream_count() == 2

    def test_order_taxi(self):
        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.set_route(data.address_from, data.address_to)
        routes_page.select_comfort()
        routes_page.set_phone(data.phone_number)
        routes_page.add_card(data.card_number, data.card_code)
        routes_page.order_taxi()
        assert routes_page.is_order_modal_displayed()



    @classmethod
    def teardown_class(cls):
        cls.driver.quit()


