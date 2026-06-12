# -*- coding: utf-8 -*

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

class ChromeDriver():

    def __init__(self):
        
        self.options = Options()
        self.options.add_argument("--lang=en-us")
        self.options.add_argument("--enable-features=NetworkService,NetworkServiceInProcess")
        self.options.add_argument("--incognito")
        self.options.add_argument('--no-sandbox')             # 必備：跳過沙盒環境檢查
        self.options.add_argument('--disable-dev-shm-usage')  # 必備：強制 Chrome 使用 /tmp 而非共享記憶體
        self.options.add_argument('--window-size=1920,1080')   # 建議加上，避免 headless 預設解析度太小
        
    def get_chromedriver(self) -> webdriver:
        
        return webdriver.Chrome(options=self.options)
    
    def get_headless_chromedriver(self) -> webdriver:
        
        self.options.add_argument("--headless")
        self.options.add_argument("--disable-gpu")

        return webdriver.Chrome(options=self.options)
