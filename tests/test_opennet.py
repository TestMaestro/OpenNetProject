import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from time import sleep

class TestOpenNet():
    @pytest.mark.core
    def test_opennet_project(self, mobile_driver):
        mobile_driver.get("https://m.twitch.tv")
        
        wait = WebDriverWait(mobile_driver, 10)
        # 點「繼續使用網頁版」
        # 先試直接找
        continue_web = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//*[contains(text(), '繼續使用網頁版')]")
            ))
        mobile_driver.execute_script("arguments[0].click();", continue_web)
        browse = wait.until(EC.element_to_be_clickable(
            (By.XPATH, "//*[@id='root']/div[2]/a[2]/div[1]")
        ))
        mobile_driver.execute_script("arguments[0].click();", browse)
        # 搜尋
        search_input = wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, "input[type='search']")))
        search_input.send_keys("StarCraft II")
        search_input.send_keys(Keys.RETURN)
        # 點第3個 streamer（index 從 0 開始，所以第3個是 [2]）
        streamers = wait.until(EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "#page-main-content-wrapper > div > div > section:nth-child(1) > div > button")
        ))
        mobile_driver.execute_script("arguments[0].scrollIntoView();", streamers[2])
        mobile_driver.execute_script("arguments[0].click();", streamers[2])

        # 等直播頁載入後截圖
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "video")))
        sleep(15)
        mobile_driver.save_screenshot("screenshots/twitch_streamer.png")

    