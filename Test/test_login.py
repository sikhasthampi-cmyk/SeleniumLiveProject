import time

import password
import pytest
import self
import username
from selenium.webdriver.common.by import By

from Constant import Constants
from Pages.Login_page import Login_page
from Test.conftest import browserinstance
from Utilities.ExcelUtility import ExcelUtility


class Testlogin:
    @pytest.mark.run(order=1)
    @pytest.mark.description("TC for Valid username and Password")
    @pytest.mark.smoke
    def test_loginvalidcred(self,browserinstance):   #Creating a funtion () inside a class called a method
        self.driver=browserinstance
        self.driver.get(Constants.URL)  # self.driver.get (Filename(Constants).Variable name(URL)
        self.driver.maximize_window()
        excelutility=ExcelUtility(Constants.FILEPATH)
        username=excelutility.get_string_data(2,1,Constants.LOGINPAGE)
        password=excelutility.get_string_data(2,2,Constants.LOGINPAGE)
        loginpage=Login_page(self.driver)
        loginpage.enter_username(username).enter_password(password)
        homepage=loginpage.click_submit()
        #loginpage.click_submit()
        # TC 1- Sign in with valid username and password
        """message=self.driver.find_element(By.XPATH,"//input[@placeholder='Username']")
        message.send_keys(username)
        password_box=self.driver.find_element(By.XPATH,"//input[@placeholder='Password']")
        password_box.send_keys(password)
        submit_button=self.driver.find_element(By.XPATH,"//button[@type='submit']")
        submit_button.click()"""
        # Using assertion below to check the expected result meet
        currenturl = self.driver.current_url
        assert currenturl=="https://groceryapp.uniqassosiates.com/admin"




      # TC-2  Sign in with invalid username and valid password
    @pytest.mark.run(order=2)
    @pytest.mark.description("TC for invalid username and valid Password")
    def test_logininvalidusername(self, browserinstance):
        self.driver = browserinstance
        self.driver.get(Constants.URL)
        self.driver.maximize_window()
        excelutility = ExcelUtility(Constants.FILEPATH)
        username = excelutility.get_string_data(4, 1, Constants.LOGINPAGE)
        password = excelutility.get_string_data(4, 2, Constants.LOGINPAGE)
        loginpage = Login_page(self.driver)
        loginpage.enter_username(username).enter_password(password).click_submit()
       # loginpage.enter_password(password)
        #loginpage.click_submit()
        """username_box=self.driver.find_element(By.XPATH,"//input[@placeholder='Username']")
        username_box.send_keys(username)
        password_box = self.driver.find_element(By.XPATH, "//input[@placeholder='Password']")
        password_box.send_keys(password)
        submit_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        submit_button.click()"""
        currenturl = self.driver.current_url
        assert currenturl=="https://groceryapp.uniqassosiates.com/admin/login"

        # TC-3  Sign in with valid username and invalid password
    @pytest.mark.run(order=3)
    @pytest.mark.description("Tc for valid username with invalid password ")
    def test_loginvalidpassword(self, browserinstance, password1=None):
        self.driver = browserinstance
        self.driver.get(Constants.URL)
        self.driver.maximize_window()
        excelutility = ExcelUtility(Constants.FILEPATH)
        username = excelutility.get_string_data(5, 1, Constants.LOGINPAGE)
        password = excelutility.get_string_data(5, 2, Constants.LOGINPAGE)
        loginpage = Login_page(self.driver)
        loginpage.enter_username(username).enter_password(password).click_submit()
       # loginpage.enter_password(password)
        #loginpage.click_submit()
        """username_box= self.driver.find_element(By.XPATH, "//input[@placeholder='Username']")
        username_box.send_keys(username)
        password_box = self.driver.find_element(By.XPATH, "//input[@placeholder='Password']")
        password_box.send_keys(password)
        submit_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        submit_button.click()"""
        currenturl = self.driver.current_url
        assert currenturl == "https://groceryapp.uniqassosiates.com/admin/login"

        # TC-4  Sign in with invalid username and invalid password
    @pytest.mark.run(order=4)
    @pytest.mark.discription("Tc for invalid username and password ")
    @pytest.mark.parametrize("username",["user1","test1","data1"]) # to execute multiple test data for same test case
    def test_logininvalidcred(self, browserinstance,username):
        self.driver = browserinstance
        self.driver.get(Constants.URL)
        self.driver.maximize_window()
        excelutility = ExcelUtility(Constants.FILEPATH)
        username = excelutility.get_string_data(5, 1, Constants.LOGINPAGE)
        password = excelutility.get_string_data(5, 2, Constants.LOGINPAGE)
        loginpage = Login_page(self.driver)
        loginpage.enter_username(username).enter_password(password).click_submit()
        #loginpage.enter_password(password)
        #loginpage.click_submit()
        """username_box= self.driver.find_element(By.XPATH, "//input[@placeholder='Username']")
        username_box.send_keys(username)
        password_box = self.driver.find_element(By.XPATH, "//input[@placeholder='Password']")
        password_box.send_keys(password)
        submit_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        submit_button.click()"""

        # Checking weather the Expected result meet by adding assertion
        currenturl = self.driver.current_url
        assert currenturl == "https://groceryapp.uniqassosiates.com/admin/login"









