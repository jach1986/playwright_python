class BasePage:
    URL = ""

    def __init__(self, page):
        self.page = page

    @classmethod
    def start(cls, page):
        # cls becomes automatically to LoginPage or InventoryPage
        page_object = cls(page)
        page_object.open()
        return page_object
    
    def open(self):
        if not self.URL:
            raise ValueError(f"{self.__class__.__name__} Undefined or empty URL.")
        self.page.goto(self.URL)
        return self

    def get_current_url(self):
        return self.page.url

    def take_screenshot(self, path):
        self.page.screenshot(path=path)