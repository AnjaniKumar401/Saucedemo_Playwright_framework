from pages.base_page import BasePage


class InventoryPage(BasePage):
    # ---------- Locators ----------
    PAGE_TITLE = ".title"
    INVENTORY_ITEM = ".inventory_item"
    ITEM_NAME = ".inventory_item_name"
    ITEM_PRICE = ".inventory_item_price"
    ADD_TO_CART_BTN = "button.btn_inventory"
    CART_BADGE = ".shopping_cart_badge"
    CART_LINK = ".shopping_cart_link"
    SORT_DROPDOWN = ".product_sort_container"
    MENU_BUTTON = "#react-burger-menu-btn"
    LOGOUT_LINK = "#logout_sidebar_link"

    def is_loaded(self) -> bool:
        return self.get_text(self.PAGE_TITLE).strip() == "Products"

    def get_product_names(self) -> list:
        return self.get_all_texts(self.ITEM_NAME)

    def get_product_prices(self) -> list:
        raw = self.get_all_texts(self.ITEM_PRICE)
        return [float(p.replace("$", "")) for p in raw]

    def add_product_to_cart_by_name(self, product_name: str):
        item = self.page.locator(self.INVENTORY_ITEM).filter(has_text=product_name)
        item.locator(self.ADD_TO_CART_BTN).click()
        return self

    def add_first_n_products_to_cart(self, n: int = 1):
        buttons = self.page.locator(self.ADD_TO_CART_BTN)
        for i in range(n):
            buttons.nth(0).click()  # index 0 each time — list re-renders after each add
        return self

    def get_cart_count(self) -> int:
        if self.count(self.CART_BADGE) == 0:
            return 0
        return int(self.get_text(self.CART_BADGE))

    def go_to_cart(self):
        self.click(self.CART_LINK)
        return self

    def sort_by(self, option_value: str):
        """
        option_value options: 'az', 'za', 'lohi', 'hilo'
        """
        self.select_option(self.SORT_DROPDOWN, option_value)
        return self

    def logout(self):
        self.click(self.MENU_BUTTON)
        self.wait_for_visible(self.LOGOUT_LINK)
        self.click(self.LOGOUT_LINK)
        return self
