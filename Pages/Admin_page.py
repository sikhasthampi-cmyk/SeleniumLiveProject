from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

from Utilities.PageUtility import PageUtility
from Utilities.WaitUtility import WaitUtility


class Admin_page:
    def __init__(self,driver):
        self.driver = driver
        self.waitutility = WaitUtility()
        self.pageutility = PageUtility()
        self.newuser = (By.XPATH, "//a[@class='btn btn-rounded btn-danger']")
        self.usernamelocator = (By.XPATH, "//input[@id='username']")
        self.passwordlocator = (By.XPATH, "//input[@id='password']")
        self.usertype = (By.XPATH, "//select[@id='user_type']")
        self.savelocator = (By.XPATH, "//i[@class='fa fa-save']")

    def click_newuser(self):
        newuser = self.driver.find_element(*self.newuser)
        newuser.click()
        return self
    def click_username(self,username):
        username = self.driver.find_element(*self.usernamelocator)
        username.send_keys("Nancy")
        return self
    def click_password(self,password):
        password = self.driver.find_element(*self.passwordlocator)
        password.send_keys("1234")
        return self
    def click_usertype(self,usertype):
        usertype = self.driver.find_element(*self.usertype)
        #select = Select(usertype)
        #select.select_by_value("staff")
        self.pageutility.selectuser(usertype)
        return self
    def click_save(self):
        save = self.driver.find_element(*self.savelocator)
        self.waitutility.wait_until_clickable(self.driver,save)
        save.click()
        return self