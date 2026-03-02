import time

import pytest
from selenium.webdriver.common.by import By

from Constant import Constants
from Pages.Login_page import Login_page
from Pages.News_page import News_page
from Utilities.ExcelUtility import ExcelUtility


class Test_news:
    @pytest.mark.description("Verifies navigation from Manage News to Home after admin login.")
    def test_managenews(self,browserinstance):
        self.driver=browserinstance
        self.driver.get(Constants.URL)
        self.driver.maximize_window()
        excelutility = ExcelUtility(Constants.FILEPATH)
        username = excelutility.get_string_data(2, 1, Constants.LOGINPAGE)
        password = excelutility.get_string_data(2, 2, Constants.LOGINPAGE)
        loginpage = Login_page(self.driver)
        loginpage.enter_username(username).enter_password(password)
        #loginpage.enter_password(password)
        homepage=loginpage.click_submit()
        managenews=homepage.click_moreinfo()  # navigation page = currentpage.click_moreinfo
        managenews.click_home()
        """message = self.driver.find_element(By.XPATH, "//input[@placeholder='Username']")
        message.send_keys(username)
        password_box = self.driver.find_element(By.XPATH, "//input[@placeholder='Password']")
        password_box.send_keys(password)
        submit_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        submit_button.click()
        #time.sleep(5)
        moreinfo=self.driver.find_element(By.XPATH, "//a[@href='https://groceryapp.uniqassosiates.com/admin/list-news' and @class='small-box-footer']")
        moreinfo.click()
        home=self.driver.find_element(By.XPATH,"//a[@href='https://groceryapp.uniqassosiates.com/admin/home' and normalize-space()='Home']")
        home.click()"""
        # Using assertion below to check the expected result meets, by  going back to home page
        currenturl = self.driver.current_url
        assert currenturl=="https://groceryapp.uniqassosiates.com/admin/home"

    @pytest.mark.description("Verifies that an admin user can create and save a new news entry successfully.")
    def test_addnews(self, browserinstance):
        self.driver = browserinstance
        self.driver.get(Constants.URL)
        self.driver.maximize_window()
        excelutility = ExcelUtility(Constants.FILEPATH)
        username = excelutility.get_string_data(2, 1, Constants.LOGINPAGE)
        password = excelutility.get_string_data(2, 2, Constants.LOGINPAGE)
        loginpage = Login_page(self.driver)
        loginpage.enter_username(username).enter_password(password)
        #loginpage.enter_password(password)
        homepage=loginpage.click_submit()
        #testnews = News_page(self.driver)
        testnews=homepage.click_moreinfo()
        testnews.click_new().click_textbox().click_save()
       # testnews.click_save()
        """message = self.driver.find_element(By.XPATH, "//input[@placeholder='Username']")
        message.send_keys(username)
        password_box = self.driver.find_element(By.XPATH, "//input[@placeholder='Password']")
        password_box.send_keys(password)
        submit_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        submit_button.click()
        # time.sleep(5)
        moreinfo = self.driver.find_element(By.XPATH,"//a[@href='https://groceryapp.uniqassosiates.com/admin/list-news' and @class='small-box-footer']")
        moreinfo.click()
        new=self.driver.find_element(By.XPATH, "//a[@class='btn btn-rounded btn-danger']")
        new.click()
        textbox=self.driver.find_element(By.XPATH,"//textarea[@id='news']")
        textbox.send_keys("Hello Sellenium")
        save=self.driver.find_element(By.XPATH,"//button[@class='btn btn-danger']")
        save.click()
        time.sleep(5)"""

    @pytest.mark.description("Verify that the Reset button works correctly on the Manage News page")
    def test_reset(self, browserinstance):

        self.driver = browserinstance
        self.driver.get(Constants.URL)
        self.driver.maximize_window()
        excelutility = ExcelUtility(Constants.FILEPATH)
        username = excelutility.get_string_data(2, 1, Constants.LOGINPAGE)
        password = excelutility.get_string_data(2, 2, Constants.LOGINPAGE)
        loginpage = Login_page(self.driver)
        loginpage.enter_username(username).enter_password(password)
       # loginpage.enter_password(password)
        homepage = loginpage.click_submit()
        #testnews = News_page(self.driver)
        managenews=homepage.click_moreinfo()
        managenews.click_reset()
        """message = self.driver.find_element(By.XPATH, "//input[@placeholder='Username']")
        message.send_keys(username)
        password_box = self.driver.find_element(By.XPATH, "//input[@placeholder='Password']")
        password_box.send_keys(password)
        submit_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        submit_button.click()
        # time.sleep(5)
        #moreinfo = self.driver.find_element(By.XPATH,"//a[@href='https://groceryapp.uniqassosiates.com/admin/list-news' and @class='small-box-footer']")
        moreinfo = self.driver.find_element(By.XPATH, "//a[@href='https://groceryapp.uniqassosiates.com/admin/list-news' and @class='small-box-footer']")
        moreinfo.click()
        reset = self.driver.find_element(By.XPATH,"//a[@class='btn btn-rounded btn-warning']")
        reset.click()"""
        # Using assertion below to check the expected result meets, by staying in same page after reset.
        currenturl = self.driver.current_url
        assert currenturl =="https://groceryapp.uniqassosiates.com/admin/list-news"

    @pytest.mark.description("Verify that admin can search news by title from the Manage News page.")
    def test_search(self, browserinstance):
        self.driver = browserinstance
        self.driver.get(Constants.URL)
        self.driver.maximize_window()
        excelutility = ExcelUtility(Constants.FILEPATH)
        username = excelutility.get_string_data(2, 1, Constants.LOGINPAGE)
        password = excelutility.get_string_data(2, 2, Constants.LOGINPAGE)
        loginpage = Login_page(self.driver)
        loginpage.enter_username(username).enter_password(password) #Chaining fn
        #loginpage.enter_password(password)
        homepage=loginpage.click_submit()
        #testnews = News_page(self.driver)
        managenews=homepage.click_moreinfo()
        managenews.click_search().click_title("Hello Sellenium").click_find()
        #testnews.click_title("Hello Sellenium")

        """message = self.driver.find_element(By.XPATH, "//input[@placeholder='Username']")
        message.send_keys(username)
        password_box = self.driver.find_element(By.XPATH, "//input[@placeholder='Password']")
        password_box.send_keys(password)
        submit_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        submit_button.click()
        # time.sleep(5)
        moreinfo = self.driver.find_element(By.XPATH,"//a[@href='https://groceryapp.uniqassosiates.com/admin/list-news' and @class='small-box-footer']")
        moreinfo.click()
        search = self.driver.find_element(By.XPATH, "//a[@class='btn btn-rounded btn-primary']")
        search.click()
        title = self.driver.find_element(By.XPATH, "//input[@class='form-control']")
        title.send_keys("Hello Sellenium")
        time.sleep(3)
        find = self.driver.find_element(By.XPATH, "//button[@class='btn btn-danger btn-fix']")
        find.click()"""
        time.sleep(3)
        # Using assertion below to check the expected result meets, by staying in below url...admin/news/index.
        currenturl = self.driver.current_url
        assert currenturl=="https://groceryapp.uniqassosiates.com/admin/news/index"


