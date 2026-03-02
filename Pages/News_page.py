from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait


from Utilities.WaitUtility import WaitUtility


class News_page:
    def __init__(self, driver):
        self.driver = driver
        self.waitutility = WaitUtility()
        self.homelocator = (By.XPATH,"//a[@href='https://groceryapp.uniqassosiates.com/admin/home' and normalize-space()='Home']")
        self.newlocator = (By.XPATH, "//a[@class='btn btn-rounded btn-danger']")
        self.textboxlocator = (By.XPATH, "//textarea[@id='news']")
        self.savelocator = (By.XPATH, "//button[@class='btn btn-danger']")
        self.resetlocator = (By.XPATH, "//a[@class='btn btn-rounded btn-warning']")
        self.searchlocator= (By.XPATH, "//a[@class='btn btn-rounded btn-primary']")
        self.titlelocator = (By.XPATH, "//input[@class='form-control']")
        self.findlocator = (By.XPATH, "//button[@class='btn btn-danger btn-fix']")




    def click_home(self):
        home = self.driver.find_element(*self.homelocator)
        home.click()
        from Pages.Home_page import Home_page
        return Home_page(self.driver)

    def click_new(self):
        new = self.driver.find_element(*self.newlocator)
        new.click()
        return self

    def click_textbox(self):
        textbox = self.driver.find_element(*self.textboxlocator)
        textbox.send_keys("Hello Sellenium")
        return self
    def click_save(self):
        save = self.driver.find_element(*self.savelocator)
        save.click()
        return self

    def click_reset(self):
        reset = self.driver.find_element(*self.resetlocator)
        reset.click()
        return self
    def click_search(self):
        search = self.driver.find_element(*self.searchlocator)
        self.waitutility.wait_until_clickable(self.driver,search)
        search.click()
        return self
    def click_title(self,title):
        title = self.driver.find_element(*self.titlelocator)
        title.send_keys("Hello Sellenium")
        return self
    def click_find(self):
        find = self.driver.find_element(*self.findlocator)
        find.click()
        return self