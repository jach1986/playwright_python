from pages.base_page import BasePage


class LoginPage(BasePage):

    URL = "/"  
    # @property: Clean locators are evaluated when used    
    @property  # returns locator for username input
    def username_input(self):
        return self.page.get_by_placeholder("Username")

    @property
    def password_input(self):
        return self.page.get_by_placeholder("Password")

    @property
    def login_button(self):
        return self.page.get_by_role("button", name="Login")

    @property
    def error_banner(self):
        return self.page.get_by_role("alert")

    # private method, do not call it into the test
    def _fill_credentials(self, username, password):
        self.username_input.fill(username)
        self.password_input.fill(password)

    # public method, to open the BASE_URL from .env.prod file
    # def open(self):
    #     self.page.goto("/")
    #     return self # to chain login_page.open().login(...)

    def login(self, username, password):
        self._fill_credentials(username, password)
        self.login_button.click()



