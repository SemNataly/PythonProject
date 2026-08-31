#Локаторы для сайта https://www.saucedemo.com/ (только CSS)

# Локаторы для страницы авторизации
class LoginPageLocators:

    # Логотип
    LOGO_CSS = ".login_logo"

    # Поле ввода логина
    USERNAME_INPUT_CSS = "#user-name"

    # Поле ввода пароля
    PASSWORD_INPUT_CSS = "#password"

    # Кнопка входа
    LOGIN_BUTTON_CSS = "#login-button"

    # Блок с тестовыми данными
    CREDENTIALS_BLOCK_CSS = "#login_credentials"

    # Сообщение об ошибке
    ERROR_MESSAGE_CSS = "[data-test='error']"


#Локаторы для страницы со списком товаров, после успешной авторизации
class InventoryPageLocators:

    # Счётчик товаров в корзине
    CART_BADGE_CSS = ".shopping_cart_badge"

    # Список всех товаров
    INVENTORY_ITEMS_CSS = ".inventory_item"

    # Заголовок страницы
    PAGE_TITLE_CSS = ".title"

    # Кнопка корзины
    SHOPPING_CART_CSS = ".shopping_cart_link"

    # Первый товар
    FIRST_ITEM_CSS = ".inventory_item:first-child"

    # Кнопка Add to cart у первого товара
    ADD_TO_CART_CSS = ".inventory_item:first-child .btn_inventory"

    # Цены всех товаров
    ITEM_PRICE_CSS = ".inventory_item_price"

    # Фильтр по товарам
    FILTER_SELECT_CSS = ".product_sort_container"

    # Бургер-меню
    BURGER_MENU_CSS = "#react-burger-menu-btn"

    # Кнопка выхода (Logout)
    LOGOUT_BUTTON_CSS = "#logout_sidebar_link"

# Локаторы для страницы корзины с добавленным первым товаром
class CartPageLocators:

    # Заголовок страницы
    PAGE_TITLE_CSS = ".title"

    # Товар в корзине
    CART_ITEM_CSS = ".cart_item"

    # Кнопка Checkout
    CHECKOUT_BUTTON_CSS = "#checkout"

    # Кнопка Continue Shopping
    CONTINUE_SHOPPING_CSS = "#continue-shopping"

    #Кнопка Remove
    REMOVE_BUTTON_CSS = "#remove-sauce-labs-backpack"


#Локаторы для страницы оформления заказа
class CheckoutPageLocators:

    # Поле ввода имени
    FIRST_NAME_INPUT_CSS = "#first-name"

    # Поле ввода фамилии
    LAST_NAME_INPUT_CSS = "#last-name"

    # Поле ввода индекса
    POSTAL_CODE_INPUT_CSS = "#postal-code"

    # Кнопка Continue
    CONTINUE_BUTTON_CSS = "#continue"

    #Кнопка Cancel
    CANCEL_BUTTON_CSS = "#cancel"


#Локаторы для страницы завершения заказа
class CheckoutCompleteLocators:

    # Заголовок "Thank you for your order!"
    COMPLETE_HEADER_CSS = ".complete-header"

    # Кнопка Back to products
    BACK_HOME_BUTTON_CSS = "#back-to-products"

    # Кнопка Generate PDF order
    GENERATE_PDF_BUTTON_CSS = "#generate-pdf-order"

    # Кнопка Finish (завершить заказ)
    FINISH_BUTTON_CSS = "#finish"

