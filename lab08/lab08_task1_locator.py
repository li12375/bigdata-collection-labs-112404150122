# -*- coding: utf-8 -*-
"""实践8（教材实践10） 任务一：Locator 定位器专项练习（四种定位方式）"""
import os

os.environ["PLAYWRIGHT_BROWSERS_PATH"] = r"D:\ms-playwright"
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.baidu.com", wait_until="domcontentloaded")

    kw_css = page.locator("#kw")
    print("CSS 选择器 #kw 命中：", kw_css.count())

    kw_xpath = page.locator("xpath=//*[@id='kw']")
    print("XPath //*[@id='kw'] 命中：", kw_xpath.count())

    btn = page.get_by_role("button", name="百度一下")
    print("语义化定位 button[name='百度一下'] 命中：", btn.count())

    links = page.locator("a")
    print("批量定位 a 命中：", links.count())
    print("前 5 个链接文本：", links.all_text_contents()[:5])
    browser.close()
