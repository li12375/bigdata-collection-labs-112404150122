# -*- coding: utf-8 -*-
"""实践8（教材实践10） 任务二：内容提取专项练习"""
import os

os.environ["PLAYWRIGHT_BROWSERS_PATH"] = r"D:\ms-playwright"
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.baidu.com", wait_until="domcontentloaded")

    print("输入框 placeholder：", page.locator("#kw").get_attribute("placeholder"))
    print("导航文本：", page.locator("#s-top-left a").all_text_contents())
    hrefs = page.locator("a[href]").evaluate_all("els => els.map(e => e.href)")
    print("链接数量：", len(hrefs), "前 3 个：", hrefs[:3])
    browser.close()
