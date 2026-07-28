from pages.base_page import BasePage


class LoginPage(BasePage):
    # ---------- Locators ----------
    USERNAME_INPUT = "#user-name"
    PASSWORD_INPUT = "#password"
    LOGIN_BUTTON = "#login-button"
    ERROR_MESSAGE = "[data-test='error']"
    ERROR_CLOSE_BUTTON = ".error-button"

    # ---------- Actions ----------
    def open(self):
        self.page.goto("/")
        return self

    def login(self, username: str, password: str):
        self.fill(self.USERNAME_INPUT, username)
        self.fill(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
        return self

    def get_error_message(self) -> str:
        self.wait_for_visible(self.ERROR_MESSAGE)
        return self.get_text(self.ERROR_MESSAGE)

    def is_login_button_visible(self) -> bool:
        return self.is_visible(self.LOGIN_BUTTON)
