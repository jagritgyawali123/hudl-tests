from pages.base_page import BasePage

class LoginPage(BasePage):
    EMAIL_INPUT = "input#username"
    CONTINUE_BUTTON = "button[type='submit']"
    PASSWORD_INPUT = "input#password"
    LOGIN_BUTTON = "button[type='submit']"
    EMAIL_ERROR = "div#error-cs-email-invalid.ulp-error-info"  
    LOGIN_ERROR = "span#error-element-password.ulp-input-error-message"
    DASHBOARD_SELECTOR = "a[href*='home']"

    def enter_email(self, email):
        self.page.fill(self.EMAIL_INPUT, email)

    def click_continue(self):
        self.page.click(self.CONTINUE_BUTTON)

    def enter_password(self, password):
        self.page.fill(self.PASSWORD_INPUT, password)

    def click_login(self):
        self.page.click(self.LOGIN_BUTTON)

    def login(self, username, password):
        self.enter_email(username)
        self.click_continue()
        self.enter_password(password)
        self.click_login()

    def get_email_error(self):
        return self.page.text_content(self.EMAIL_ERROR)

    def get_login_error(self):
        return self.page.text_content(self.LOGIN_ERROR)

    def is_logged_in(self):
        return self.page.is_visible(self.DASHBOARD_SELECTOR)
