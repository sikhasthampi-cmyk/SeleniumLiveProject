import time
from unittest import TestCase

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

from Constant import Constants
from Pages.Admin_page import Admin_page
from Pages.Login_page import Login_page
from Utilities.ExcelUtility import ExcelUtility


class Test_admin:
    @pytest.mark.description("Verify that the adding newuser and save successfully")
    def test_adminuser(self, browserinstance):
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
        #testadmin = Admin_page(self.driver)
        adminuser=homepage.click_adminuser()
        adminuser.click_newuser().click_username("Nancy").click_password("1234").click_usertype("Staff").click_save()
        #testadmin.click_username("Nancy").testadmin.click_password("1234").testadmin.click_usertype("Staff").testadmin.click_save() ???
        #testadmin.click_password("1234")
        #testadmin.click_usertype("Staff")
        #testadmin.click_save()


        """message = self.driver.find_element(By.XPATH, "//input[@placeholder='Username']")
        message.send_keys(username)
        password_box = self.driver.find_element(By.XPATH, "//input[@placeholder='Password']")
        password_box.send_keys(password)
        submit_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
        submit_button.click()
        adminuser = self.driver.find_element(By.XPATH, "//a[@href='https://groceryapp.uniqassosiates.com/admin/list-admin' and @class='small-box-footer']")
        adminuser.click()
        newuser = self.driver.find_element(By.XPATH, "//a[@class='btn btn-rounded btn-danger']")
        newuser.click()
        username = self.driver.find_element(By.XPATH, "//input[@id='username']")
        username.send_keys("Nancy")
        password = self.driver.find_element(By.XPATH, "//input[@id='password']")
        password.send_keys("1234")
        usertype = self.driver.find_element(By.XPATH, "//select[@id='user_type']")
        select = Select(usertype)
        select.select_by_value("staff")
        #time.sleep(2)
        save=self.driver.find_element(By.XPATH, "//i[@class='fa fa-save']")
        save.click()"""
        #
        #currenturl = self.driver.current_url
        #assert currenturl == "https://groceryapp.uniqassosiates.com/admin/list-admin?add=1"


    """ select = Select(selectcolor)  # Syntax for dropdown select
     select.select_by_index(1)
     select.select_by_value("Yellow")"""

