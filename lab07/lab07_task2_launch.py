# -*- coding: utf-8 -*-
"""实践7 任务2：启动浏览器并访问页面"""
import os

os.environ["PLAYWRIGHT_BROWSERS_PATH"] = r"D:\ms-playwright"
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)  # 有头模式，能看到窗口
    page = browser.new_page()                    # 在默认上下文中新建页面
    page.goto("https://www.baidu.com")
    print("页面标题：", page.title())
    print("当前 URL：", page.url)
    browser.close()
