from selenium.webdriver.common.by import By


from Utilities.WaitUtility import WaitUtility



class Home_page:
    def __init__(self,driver):
        self.driver = driver
        self.waitutility = WaitUtility()
        self.adminlocator = (By.XPATH,"//img[@src='https://groceryapp.uniqassosiates.com/public/assets/admin/dist/img/avatar5.png' and @class='img-circle']")
        self.logoutlocator = (By.XPATH, "//i[@class='ace-icon fa fa-power-off']")
        self.adminuser = (By.XPATH,"//a[@href='https://groceryapp.uniqassosiates.com/admin/list-admin' and @class='small-box-footer']")
        self.moreinfolocator=(By.XPATH,"//a[@href='https://groceryapp.uniqassosiates.com/admin/list-news' and @class='small-box-footer']")

    def click_admin(self):
        admin = self.driver.find_element(*self.adminlocator)
        admin.click()
        return self

    def click_logout(self):
        logout_icon = self.driver.find_element(*self.logoutlocator)
        self.waitutility.wait_until_clickable(self.driver,logout_icon)
        logout_icon.click()
        from Pages.Login_page import Login_page
        return Login_page(self.driver)

    def click_adminuser(self):
        adminuser = self.driver.find_element(*self.adminuser)
        adminuser.click()
        from Pages.Admin_page import Admin_page
        return Admin_page(self.driver)

    def click_moreinfo(self):
        moreinfo = self.driver.find_element(*self.moreinfolocator)
        moreinfo.click()
        from Pages.News_page import News_page
        return News_page(self.driver)