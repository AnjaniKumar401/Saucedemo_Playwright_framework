from pages.base_page import BasePage


class CartPage(BasePage):
    # ---------- Locators ----------
    CART_ITEM = ".cart_item"
    CART_ITEM_NAME = ".inventory_item_name"
    REMOVE_BTN = "button.cart_button"
    CHECKOUT_BTN = "#checkout"
    CONTINUE_SHOPPING_BTN = "#continue-shopping"

    def get_cart_item_names(self) -> list:
        return self.get_all_texts(self.CART_ITEM_NAME)

    def get_cart_item_count(self) -> int:
        return self.count(self.CART_ITEM)

    def remove_item_by_name(self, product_name: str):
        item = self.page.locator(self.CART_ITEM).filter(has_text=product_name)
        item.locator(self.REMOVE_BTN).click()
        return self

    def proceed_to_checkout(self):
        self.click(self.CHECKOUT_BTN)
        return self

    def continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING_BTN)
        return self
