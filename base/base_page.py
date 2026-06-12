# -*- coding: utf-8 -*

import os
import logging
import datetime
import urllib.parse
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from configs.settings import SCREENSHOT_DIR
from time import sleep

LOGGER = logging.getLogger(__name__)

class BasePage(object):
    
    def __init__(self, driver):
        self.driver = driver
        self.explicit_waits = 10
        self.implicitly_waits = 10
        self.long_timeout = 60
    
    def open_page(self, domain, *args, **kwargs):
        uri = "/".join(list(args))
        url = urllib.parse.urljoin(domain, uri)
        LOGGER.info(f"Open Page. URL: {url}")
        self.driver.get(url)

    def screenshot(self, filename=None):
        """
        Take a screenshot of the current open web page
        """
        if not filename:
            test_case_name = os.environ.get("PYTEST_CURRENT_TEST").split("/")[-1].split(" ")[0]
            filename = f"{test_case_name}_{str(datetime.datetime.now().strftime('%Y%m%d%H%M%S'))}.png"
            if len(filename) >= 200:
                filename = f"{test_case_name}_{str(datetime.datetime.now().strftime('%Y%m%d%H%M%S'))}.png"
        
        full_filename = os.path.join(SCREENSHOT_DIR, filename)

        try:
            if not os.path.exists(SCREENSHOT_DIR):
                os.makedirs(SCREENSHOT_DIR)
            self.driver.save_screenshot(full_filename)
            # allure.attach(self.driver.get_screenshot_as_png(),
            #             name=fileName,
            #             attachment_type=allure.attachment_type.PNG)
            LOGGER.info("Screenshot save to directory: " + full_filename)
            
        except Exception as e:
            LOGGER.error("Exception Occurred when taking screenshot")
            LOGGER.error(f"REASON: {e}")
            # raise e

    def get_title(self) -> str:
        return self.driver.title

    #def close_browser(self):
     #   self.driver.close()
     #   self.driver.quit()
     #   LOGGER.info("Browser Close Successfully.")
    
    def get_element(self, locator):

        try:

            element = WebDriverWait(self.driver, self.explicit_waits).until(
                EC.presence_of_element_located(locator=locator)
            )

            return element

        except Exception as e:
            LOGGER.error (f"Element {locator} not get.")
            LOGGER.error (f"REASON: {e}")
            raise e

    def get_text(self, locator) -> str:

        try:

            element = self.get_element(locator=locator)
            return element.text
        
        except Exception as e:
            LOGGER.error (f"Get Element {locator} text occur error.")
            LOGGER.error (f"REASON: {e}")
            raise e 

    def find_web_element(self, locator):
        
        try:
            
            return self.driver.find_element(*locator)

        except Exception as e:
            LOGGER.error (f"Element {locator} not found.")
            LOGGER.error (f"REASON: {e}")
            raise e

    def click_element(self, locator):

        try:
            self.wait_element_clickable(locator)
            element = self.get_element(locator)
            element.click()

        except Exception as e:
            LOGGER.error (f"REASON: {e.args}.")
            raise e
            

    def input_text(self, locator, text):
        element = self.get_element(locator=locator)
        self.delete_text(locator=locator)
        element.send_keys(text)
    
    def input_card(self, locator, text):
        element = self.get_element(locator=locator)
        element.send_keys(text)

    def delete_text(self, locator):
        element = self.get_element(locator)
        element.clear()
    
    def wait_element_display(self, locator):
        try:
            WebDriverWait(self.driver, self.explicit_waits).until(
                EC.presence_of_element_located(locator=locator)
                )
            
            return True

        except Exception as e:
            LOGGER.error(f"ELEMENT {locator} NOT FOUND WITHIN GIVEN TIME!")
            LOGGER.error(f"REASON: {e.args}")
            return e
    
    def wait_element_disappear(self, locator):
        try:
            WebDriverWait(self.driver, self.long_timeout).until(
                EC.invisibility_of_element_located(locator=locator)
            )
            return True

        except Exception as e:
            LOGGER.error(f"ELEMENT {locator} NOT DISAPPEAR WITHIN GIVEN TIME!")
            LOGGER.error(f"REASON: {e.args}")
            return e
        
    def wait_element_clickable(self, locator):
        try:
            WebDriverWait(self.driver, self.explicit_waits).until(
                EC.element_to_be_clickable(locator)
            )
            return True

        except Exception as e:
            LOGGER.error(f"ELEMENT {locator} IS NOT CLICKABLE WITHIN GIVEN TIME!")
            LOGGER.error(f"REASON: {e.args}")
            return e

    def verify_text_label(self, locator, expected_value):
        sleep(1)
        actual_value = self.get_text(locator=locator)
        assert actual_value == expected_value
        LOGGER.info(f"Verify text is match with expected value {expected_value}")
