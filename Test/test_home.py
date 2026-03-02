import time

import pytest
from selenium.webdriver.common.by import By

from Constant import Constants
from Pages.Home_page import Home_page
from Pages.Login_page import Login_page
from Utilities.ExcelUtility import ExcelUtility


class TestHome:
    @pytest.mark.description("Check whether the admin user can successfully log out and return to the login page")
    @pytest.mark.flaky(reruns=2)
    def test_logout(self,crossbrowser):
        self.driver=crossbrowser
        self.driver.get(Constants.URL)
        self.driver.maximize_window()
        excelutility = ExcelUtility(Constants.FILEPATH)
        username = excelutility.get_string_data(2, 1, Constants.LOGINPAGE)
        password = excelutility.get_string_data(2, 2, Constants.LOGINPAGE)
        loginpage = Login_page(self.driver)
        loginpage.enter_username(username).enter_password(password)
        homepage = loginpage.click_submit()
       # loginpage.enter_password(password)
       # loginpage.click_submit()
       # homepage = Homepage(self.driver)
        homepage.click_admin()
        loginpage = homepage.click_logout()

        """admin=self.driver.find_element(By.XPATH, "//img[@src='https://groceryapp.uniqassosiates.com/public/assets/admin/dist/img/avatar5.png' and @class='img-circle']")
        admin.click()
        time.sleep(2)
        logout_icon=self.driver.find_element(By.XPATH, "//i[@class='ace-icon fa fa-power-off']")
        logout_icon.click()"""
        time.sleep(2)
        # By using assertion below verifing that the logout action redirects the user to the login page by validating the current URL
        currenturl = self.driver.current_url
        assert currenturl == "https://groceryapp.uniqassosiates.com/admin/login"





