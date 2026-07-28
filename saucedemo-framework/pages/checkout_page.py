from pages.base_page import BasePage


class CheckoutPage(BasePage):
    # ---------- Step 1: info form ----------
    FIRST_NAME_INPUT = "#first-name"
    LAST_NAME_INPUT = "#last-name"
    POSTAL_CODE_INPUT = "#postal-code"
    CONTINUE_BTN = "#continue"
    STEP1_ERROR = "[data-test='error']"

    # ---------- Step 2: overview ----------
    ITEM_TOTAL = ".summary_subtotal_label"
    TAX_LABEL = ".summary_tax_label"
    TOTAL_LABEL = ".summary_total_label"
    FINISH_BTN = "#finish"

    # ---------- Step 3: complete ----------
    COMPLETE_HEADER = ".complete-header"
    BACK_HOME_BTN = "#back-to-products"

    def fill_checkout_info(self, first_name: str, last_name: str, postal_code: str):
        self.fill(self.FIRST_NAME_INPUT, first_name)
        self.fill(self.LAST_NAME_INPUT, last_name)
        self.fill(self.POSTAL_CODE_INPUT, postal_code)
        self.click(self.CONTINUE_BTN)
        return self

    def get_step1_error(self) -> str:
        return self.get_text(self.STEP1_ERROR)

    def get_total_amount(self) -> str:
        return self.get_text(self.TOTAL_LABEL)

    def finish_checkout(self):
        self.click(self.FINISH_BTN)
        return self

    def get_completion_message(self) -> str:
        return self.get_text(self.COMPLETE_HEADER)

    def back_to_products(self):
        self.click(self.BACK_HOME_BTN)
        return self
