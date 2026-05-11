import time
import pytest

from pageObjects.homeLoginPage import *
from utilities.customLogger import *
from utilities.readProperties import *


class TestCase:

    baseURL = ReadConfig.getApplicationURL()
    username = ReadConfig.getUseremail()
    password = ReadConfig.getPassword()

    logger = LogGen.loggen()

    def test_login(self, setup):

        self.logger.info("Test Started")

        self.driver = setup

        self.driver.get(self.baseURL)

        self.driver.maximize_window()

        self.lp = HomePage(self.driver)

        self.logger.info("Entering Username")

        self.lp.setUserName(self.username)

        self.logger.info("Entering Password")

        self.lp.setPassword(self.password)

        self.logger.warning("Clicking Login Button")

        self.lp.setlogin()

        time.sleep(3)

        try:

            self.lp.page_login()

            assert self.lp.dashboard.is_displayed()

            self.logger.info("Login Successful")

            print("Login Successful")

        except Exception as e:

            self.logger.error("Login Failed")

            self.driver.save_screenshot(
                "./screenshots/login_failed.png"
            )

            pytest.fail(str(e))

        finally:

            self.driver.quit()