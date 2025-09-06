```python
import re
from typing import Optional
from playwright.sync_api import sync_playwright
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TwitterLinkProcessor:
    @staticmethod
    def extract_image_url(tweet_text):
        """
        从推文中提取图片URL
        
        Args:
            tweet_text: 推文内容
            
        Returns:
            str: 提取到的图片URL，如果未找到则返回空字符串
        """
        image_url_pattern = re.compile(r'(https?://\S+\.(?:jpg|jpeg|png|gif))')
        match = image_url_pattern.search(tweet_text)
        return match.group(1) if match else ""

    @staticmethod
    def ensure_playwright_browser():
        """
        确保 Playwright Chromium 浏览器已安装
        """
        with sync_playwright() as p:
            browser = p.chromium.launch()
            browser.close()

    @staticmethod
    def expand_short_url(short_url):
        """
        展开Twitter短链接为原始URL
        
        Args:
            short_url: Twitter短链接
            
        Returns:
            str: 展开后的URL，如果失败则返回原短链接
        """
        try:
            options = Options()
            options.add_argument('--headless')
            options.add_argument('--disable-gpu')
            service = Service('/path/to/chromedriver')
            driver = webdriver.Chrome(service=service, options=options)
            driver.get(short_url)
            expanded_url = driver.current_url
            driver.quit()
            return expanded_url
        except Exception as e:
            return short_url

    @staticmethod
    def extract_image_with_playwright(url):
        """
        使用 playwright 处理动态加载的页面并提取图片链接
        
        Args:
            url: 要处理的URL
            
        Returns:
            Optional[str]: 提取到的图片URL，如果未找到则返回None
        """
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page()
            page.goto(url)
            try:
                image_url = page.query_selector('img').get_attribute('src')
            except Exception as e:
                image_url = None
            browser.close()
            return image_url

    @staticmethod
    def extract_image_with_selenium(url):
        """
        使用 Selenium 处理动态加载的页面并提取图片链接
        
        Args:
            url: 要处理的URL
            
        Returns:
            Optional[str]: 提取到的图片URL，如果未找到则返回None
        """
        try:
            options = Options()
            options.add_argument('--headless')
            options.add_argument('--disable-gpu')
            service = Service('/path/to/chromedriver')
            driver = webdriver.Chrome(service=service, options=options)
            driver.get(url)
            wait = WebDriverWait(driver, 10)
            image_element = wait.until(EC.presence_of_element_located((By.TAG_NAME, 'img')))
            image_url = image_element.get_attribute('src')
            driver.quit()
            return image_url
        except Exception as e:
            return None

    @staticmethod
    def extract_short_url(tweet_text):
        """
        从推文内容中提取Twitter短链接

        Args:
            tweet_text: 推文内容

        Returns:
            str: 找到的短链接，如果没有找到返回空字符串
        
        匹配例如 https://t.co/xxxxx 的链接
        """
        short_url_pattern = re.compile(r'https://t\.co/\S+')
        match = short_url_pattern.search(tweet_text)
        return match.group(0) if match else ""
```