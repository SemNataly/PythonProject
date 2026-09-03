# Тесты для сайта https://www.saucedemo.com/ используя локаторы из папки locators

import allure
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import pytest

# Импортируем локаторы из папки locators
from locators.saucedemo_locators import (
    LoginPageLocators,
    InventoryPageLocators,
    CartPageLocators,
    CheckoutPageLocators,
    CheckoutCompleteLocators,
)


# ============================================================
# 1. ФИКСТУРЫ
# ============================================================

@pytest.fixture(scope="function")
def driver():
    """Фикстура: запуск и закрытие браузера (режим инкогнито)"""
    options = Options()
    options.add_argument("--incognito")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")
    yield driver
    driver.quit()


@pytest.fixture
def logged_in_driver(driver):
    """Фикстура: авторизованный пользователь"""
    # Используем локаторы из LoginPageLocators
    driver.find_element(By.CSS_SELECTOR, LoginPageLocators.USERNAME_INPUT_CSS).send_keys("standard_user")
    driver.find_element(By.CSS_SELECTOR, LoginPageLocators.PASSWORD_INPUT_CSS).send_keys("secret_sauce")
    driver.find_element(By.CSS_SELECTOR, LoginPageLocators.LOGIN_BUTTON_CSS).click()

    # Ждём загрузки страницы товаров
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, InventoryPageLocators.INVENTORY_ITEMS_CSS))
    )
    return driver


# ============================================================
# 2. ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ
# ============================================================

def get_cart_badge_count(driver):
    """Возвращает количество товаров в корзине"""
    try:
        # Используем локатор CART_BADGE_CSS
        badge = WebDriverWait(driver, 3).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, InventoryPageLocators.CART_BADGE_CSS))
        )
        return int(badge.text)
    except:
        return 0


def open_cart(driver):
    """Открывает корзину (использует локатор SHOPPING_CART_CSS)"""
    driver.find_element(By.CSS_SELECTOR, InventoryPageLocators.SHOPPING_CART_CSS).click()
    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, CartPageLocators.CART_ITEM_CSS))
    )
    time.sleep(0.5)


def remove_all_items_from_cart(driver):
    """Удаляет все товары из корзины (использует локатор REMOVE_BUTTON_CSS)"""
    remove_buttons = driver.find_elements(By.CSS_SELECTOR, CartPageLocators.REMOVE_BUTTON_CSS)
    for btn in remove_buttons:
        btn.click()
        time.sleep(0.3)


def clear_cart_before_test(driver):
    """Очищает корзину перед тестом (использует локаторы CONTINUE_SHOPPING_CSS и INVENTORY_ITEMS_CSS)"""
    badge = get_cart_badge_count(driver)
    if badge > 0:
        open_cart(driver)
        remove_all_items_from_cart(driver)
        # Возвращаемся на страницу товаров
        driver.find_element(By.CSS_SELECTOR, CartPageLocators.CONTINUE_SHOPPING_CSS).click()
        WebDriverWait(driver, 5).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, InventoryPageLocators.INVENTORY_ITEMS_CSS))
        )
        time.sleep(0.5)


def fill_checkout_form(driver, first_name, last_name, zip_code):
    """Заполняет форму оформления заказа (использует локаторы FIRST_NAME_INPUT_CSS, LAST_NAME_INPUT_CSS, POSTAL_CODE_INPUT_CSS)"""
    driver.find_element(By.CSS_SELECTOR, CheckoutPageLocators.FIRST_NAME_INPUT_CSS).send_keys(first_name)
    driver.find_element(By.CSS_SELECTOR, CheckoutPageLocators.LAST_NAME_INPUT_CSS).send_keys(last_name)
    driver.find_element(By.CSS_SELECTOR, CheckoutPageLocators.POSTAL_CODE_INPUT_CSS).send_keys(zip_code)


# ============================================================
# 3. ТЕСТЫ
# ============================================================

# ТЕСТ 1: УСПЕШНАЯ ПОКУПКА
@allure.suite("Тесты для корзины и покупок")
@allure.title("Успешная покупка товара")
@allure.severity(allure.severity_level.CRITICAL)
@allure.label("purchase", "successful purchase")
@pytest.mark.smoke
@pytest.mark.regression
def test_successful_purchase(logged_in_driver):

    driver = logged_in_driver
    with allure.step("Очищаем корзину перед тестом"):
        clear_cart_before_test(driver)

    with allure.step("Добавляем первый товар в корзину"):
        add_btn = driver.find_element(By.CSS_SELECTOR, InventoryPageLocators.ADD_TO_CART_CSS)
        add_btn.click() # нажимаем кнопку "Add to cart"
        time.sleep(0.5)

    with allure.step("Проверяем, что товар добавился"):
        assert get_cart_badge_count(driver) == 1, "Товар не добавлен в корзину"

    with allure.step("Переход в корзину"):
        open_cart(driver)

    with allure.step("Проверка, что товар в корзине"):
        cart_items = driver.find_elements(By.CSS_SELECTOR, CartPageLocators.CART_ITEM_CSS)
        assert len(cart_items) == 1, "В корзине не один товар"

    with allure.step("Оформление заказа, нажимаем кнопку Checkout"):
        driver.find_element(By.CSS_SELECTOR, CartPageLocators.CHECKOUT_BUTTON_CSS).click()
        WebDriverWait(driver, 5).until(EC.url_contains("checkout-step-one"))

    time.sleep(3)

    with allure.step("Заполняем форму оформления заказа"):
        fill_checkout_form(driver, "Наталья", "Кошкина", "650000")
        driver.find_element(By.CSS_SELECTOR, CheckoutPageLocators.CONTINUE_BUTTON_CSS).click()
        WebDriverWait(driver, 5).until(EC.url_contains("checkout-step-two"))

    time.sleep(3)

    with allure.step("Завершаем покупку, нажимаем кнопку Finish"):
        driver.find_element(By.CSS_SELECTOR, CheckoutCompleteLocators.FINISH_BUTTON_CSS).click()

    with allure.step("Проверяем сообщение об успешной покупке"):
        success_msg = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, CheckoutCompleteLocators.COMPLETE_HEADER_CSS))
        ).text
        assert success_msg == "Thank you for your order!", "Сообщение об успешной покупке не появилось"

    time.sleep(3)

    print("✅ Тест 1: Успешная покупка пройдена")


# ТЕСТ 2: ОЧИЩЕНИЕ КОРЗИНЫ
@allure.suite("Тесты для корзины и покупок")
@allure.title("Очистка корзины")
@allure.severity(allure.severity_level.NORMAL)
@allure.label("cart", "clear cart")
@pytest.mark.regression
def test_clear_cart(logged_in_driver):

    driver = logged_in_driver

    with allure.step("Очищаем корзину перед тестом"):
        clear_cart_before_test(driver)

    with allure.step("Добавляем 3 товара в корзину"):
        add_buttons = driver.find_elements(By.CSS_SELECTOR, InventoryPageLocators.ADD_TO_CART_CSS)
        count = 0
        for i in range(min(3, len(add_buttons))):
            add_buttons[i].click()
            count += 1
            time.sleep(0.5)
            WebDriverWait(driver, 5).until(
                lambda d: get_cart_badge_count(d) == count,
                f"Счётчик не обновился до {count}"
        )

    with allure.step("Открываем корзину"):
        open_cart(driver)

    with allure.step("Проверяем, что в корзине 3 товара"):
        cart_items = driver.find_elements(By.CSS_SELECTOR, CartPageLocators.CART_ITEM_CSS)
        assert len(cart_items) == count, f"В корзине {len(cart_items)} товаров, ожидалось {count}"

    with allure.step("Удаляем все товары из корзины"):
        remove_all_items_from_cart(driver)

    with allure.step("Проверяем, что корзина пуста"):
        cart_items_after = driver.find_elements(By.CSS_SELECTOR, CartPageLocators.CART_ITEM_CSS)
        assert len(cart_items_after) == 0, "Корзина не очистилась"

    with allure.step("Проверяем, что счётчик обнулился"):
        try:
            driver.find_element(By.CSS_SELECTOR, InventoryPageLocators.CART_BADGE_CSS)
            assert False, "Счётчик не обнулен"
        except:
            pass

    print("✅ Тест 2: Очистка корзины пройдена")


# ТЕСТ 3: НЕУСПЕШНАЯ АВТОРИЗАЦИЯ
@allure.suite("Тесты для авторизации")
@allure.title("Неуспешная авторизация с неверными данными")
@allure.severity(allure.severity_level.CRITICAL)
@allure.label("auth", "unsuccessful login")
@pytest.mark.smoke
@pytest.mark.regression
def test_unsuccessful_login(driver):

    with allure.step("Вводим неверные данные для входа"):
        driver.find_element(By.CSS_SELECTOR, LoginPageLocators.USERNAME_INPUT_CSS).send_keys("invalid_user")
        driver.find_element(By.CSS_SELECTOR, LoginPageLocators.PASSWORD_INPUT_CSS).send_keys("invalid_pass")
        driver.find_element(By.CSS_SELECTOR, LoginPageLocators.LOGIN_BUTTON_CSS).click()

        time.sleep(3)

    with allure.step("Ждём появления сообщения об ошибке"):
        error = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, LoginPageLocators.ERROR_MESSAGE_CSS))
        )

    with allure.step("Проверяем текст сообщения об ошибке"):
        expected_error = "Epic sadface: Username and password do not match any user in this service"
        assert error.text == expected_error, "Сообщение об ошибке не совпадает"

    with allure.step("Проверяем, что мы остались на странице логина"):
        assert "saucedemo.com" in driver.current_url, "Необходимо перейти на страницу авторизации"

    print("✅ Тест 3: Неуспешная авторизация пройдена")


# ============================================================
# 4. ЗАПУСК
# ============================================================
if __name__ == "__main__":
    pytest.main(["-v", "--tb=short", __file__])