import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import allure
from pages.main_page import MainPage
from utils.route_data import URL, RouteAddress


def pytest_addoption(parser):
    parser.addoption(
        '--headless',
        action='store',
        default='true',
        help='Запуск браузера: true (без окна), false (c окном)'
    )

@pytest.fixture
def driver(request):
    headless_param = request.config.getoption('--headless').lower()

    options = Options()

    if headless_param == 'true':
        options.add_argument('--headless=new')

    options.add_argument("--window-size=1920,1080")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option("useAutomationExtension", False)

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)

    yield driver

    driver.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == 'call' and report.failed:
        try:
            if 'driver' in item.funcargs:
                driver = item.funcargs['driver']

                allure.attach(
                    driver.get_screenshot_as_png(),
                    name = 'screenshot_on_failed',
                    attachment_type=allure.attachment_type.PNG
                )

        except Exception:
            pass

@pytest.fixture
def main_page(driver):
    driver.get(URL.BASE_URL)
    return MainPage(driver)

@pytest.fixture
def main_page_with_fill_address(main_page: MainPage):
    main_page.input_addres_fill_address_form(RouteAddress.FROM, RouteAddress.TO)
    main_page.wait_loading_choose_route_options()
    return main_page


@pytest.fixture
def main_page_with_tariffs_pannel(main_page_with_fill_address: MainPage):
    main_page_with_fill_address.choose_route_click_order_button()
    main_page_with_fill_address.taxi_tariff_wait_component()
    return main_page_with_fill_address

@pytest.fixture
def main_page_with_work_shooses_tarif(main_page_with_tariffs_pannel: MainPage):
    main = main_page_with_tariffs_pannel
    main.taxi_tariff_click('Рабочий')
    return main

@pytest.fixture
def main_page_get_tariff_price(main_page: MainPage):
    main_page.input_addres_fill_address_form(RouteAddress.FROM, RouteAddress.TO)
    main_page.wait_loading_choose_route_options()
    main_page.choose_route_click_order_button()
    main_page.taxi_tariff_wait_component()
    main_page.taxi_tariff_click('Рабочий')
    price = main_page.taxi_tariff_get_tariff_price()
    main_page.taxi_tariff_click_requirements_options()
    main_page.taxi_tariff_click_laptop_checkbox_options()
    return main_page, price
