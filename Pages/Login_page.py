from selenium.webdriver.common.by import By


from Utilities.WaitUtility import WaitUtility


class Login_page:
    def __init__(self,driver):  # Constructor
        self.driver=driver
        self.waitutility = WaitUtility()
        self.usernamelocator=(By.XPATH, "//input[@placeholder='Username']")
        self.passwordlocator=(By.XPATH, "//input[@placeholder='Password']")
        self.submitlocator=(By.XPATH, "//button[@type='submit']")
    def enter_username(self,username):
        usernamefield = self.driver.find_element(*self.usernamelocator)
        usernamefield.send_keys(username)
        #message = self.driver.find_element(By.XPATH, "//input[@placeholder='Username']")
        #usernamefield.send_keys(username)
        return self
    def enter_password(self,password):
        passwordfield = self.driver.find_element(*self.passwordlocator)
        passwordfield.send_keys(password)
        return self
    def click_submit(self):
        submit_button = self.driver.find_element(*self.submitlocator)
        self.waitutility.wait_until_clickable(self.driver,submit_button)
        submit_button.click()
        from Pages.Home_page import Home_page
        return Home_page(self.driver)
