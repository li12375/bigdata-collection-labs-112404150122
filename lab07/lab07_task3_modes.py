# -*- coding: utf-8 -*-
"""实践7 任务3：无头模式与有头模式对比"""
import os
import time

os.environ["PLAYWRIGHT_BROWSERS_PATH"] = r"D:\ms-playwright"
from playwright.sync_api import sync_playwright

for headless, label in [(False, "有头模式 headless=False"), (True, "无头模式 headless=True")]:
    t0 = time.time()
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)
        page = browser.new_page()
        page.goto("https://www.baidu.com", wait_until="domcontentloaded")
        print(label, "-> 标题：", page.title(), "| URL：", page.url,
              "| 耗时：%.2fs" % (time.time() - t0),
              "| 浏览器窗口可见：", "否" if headless else "是")
        browser.close()
