import pytest
import logging
import os
import datetime
from configs.settings import SCREENSHOT_DIR
from base.webdriverfactory import WebDriverFactory
from base.base_page import BasePage
from .globalvar import init_global_values, set_global_value

from pathlib import Path
from random import randint


# 2. 強制設定日誌等級，避免套件噴出 DEBUG 資訊
logging.getLogger("urllib3").setLevel(logging.WARNING)
logging.getLogger("requests").setLevel(logging.WARNING)
logging.getLogger("selenium").setLevel(logging.WARNING) # 如果有 selenium debug 也可以順便關
LOGGER = logging.getLogger(__name__)
#logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')

init_global_values()
driver = None



@pytest.mark.hookwrapper
def pytest_runtest_makereport(item):
    """
    Extends the PyTest Plugin to take and embed screenshot in html report, whenever test fails.
    :param item:
    """
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extra', [])
 
    if report.when == 'call' or report.when == "setup":
        xfail = hasattr(report, 'wasxfail')
        if (report.skipped and xfail) or (report.failed and not xfail):
            
            test_case_name = os.environ.get("PYTEST_CURRENT_TEST").split("/")[-1].split(" ")[0]
            filename = f"{test_case_name}_{str(datetime.datetime.now().strftime('%Y%m%d%H%M%S'))}.png"

            if os.path.exists(SCREENSHOT_DIR) and os.path.isdir(SCREENSHOT_DIR):
                pass
            else:
                os.mkdir(SCREENSHOT_DIR)

            full_filename = os.path.join(SCREENSHOT_DIR, filename)
            base_page = BasePage(driver=driver)
            base_page.screenshot(filename=filename)
         
            if filename:
                html = f'<div><img src="{full_filename}" alt="screenshot" style="width:304px;height:228px;" ' \
                       'onclick="window.open(this.src)" align="right"/></div>'
                extra.append(pytest_html.extras.html(html))
        report.extra = extra





@pytest.fixture(scope="function")
def mobile_driver():
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options
    
    mobile_emulation = {
    "deviceMetrics": {
        "width": 393,
        "height": 851,
        "pixelRatio": 2.75,
        "touch": True
    },
    "userAgent": "Mozilla/5.0 (Linux; Android 11; Pixel 5) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/90.0.4430.91 Mobile Safari/537.36"
    }
    chrome_options = Options()
    chrome_options.add_experimental_option("mobileEmulation", mobile_emulation)
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    _driver = webdriver.Chrome(options=chrome_options)
    yield _driver
    _driver.quit() 