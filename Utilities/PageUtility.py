from selenium.webdriver.support.select import Select


class PageUtility:
    def selectuser(self,usertype):
        select = Select(usertype)
        select.select_by_value("staff")