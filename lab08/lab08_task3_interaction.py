# -*- coding: utf-8 -*-
"""实践8（教材实践10） 任务三：页面交互操作练习（本地表单页）"""
import os

os.environ["PLAYWRIGHT_BROWSERS_PATH"] = r"D:\ms-playwright"
from playwright.sync_api import sync_playwright

URL = "file:///D:/playwright_demo/form_demo.html"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page(viewport={"width": 1000, "height": 650})
    page.goto(URL)
    page.locator("#username").fill("zhangsan")
    print("输入框值：", page.locator("#username").input_value())

    page.locator("#city").select_option(label="上海")
    print("下拉选中值：", page.locator("#city").input_value())

    page.locator("#agreement").check()
    print("复选框状态：", page.locator("#agreement").is_checked())

    page.locator("#submit").hover()
    page.locator("#submit").click()
    page.wait_for_selector("#result")
    print("提交结果：", page.locator("#result").inner_text())
    page.screenshot(path=r"D:\playwright_demo\outputs\form_demo_result.png", full_page=True)
    browser.close()
