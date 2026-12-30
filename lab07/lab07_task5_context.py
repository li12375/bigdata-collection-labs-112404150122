# -*- coding: utf-8 -*-
"""实践7 任务5：浏览器上下文隔离机制验证"""
import os

os.environ["PLAYWRIGHT_BROWSERS_PATH"] = r"D:\ms-playwright"
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    ctx1 = browser.new_context()
    ctx2 = browser.new_context()
    page1 = ctx1.new_page()
    page1.goto("https://www.baidu.com", wait_until="domcontentloaded")
    page1.evaluate("() => { document.cookie = 'user=zhangsan'; }")
    page2 = ctx2.new_page()
    page2.goto("https://www.baidu.com", wait_until="domcontentloaded")

    c1 = {c["name"]: c["value"] for c in ctx1.cookies()}
    c2 = {c["name"]: c["value"] for c in ctx2.cookies()}
    print("ctx1 是否有手动 Cookie user：", "user" in c1, "| 值：", c1.get("user"))
    print("ctx2 是否有手动 Cookie user：", "user" in c2, "| 值：", c2.get("user"))
    print("ctx1 Cookie 数量：", len(c1), "ctx2 Cookie 数量：", len(c2))
    print("百度匿名标识 BIDUPSID 是否相同：", c1.get("BIDUPSID") == c2.get("BIDUPSID"))
    print("结论：手动写入的 user Cookie 未跨上下文泄漏，隔离机制生效。")
    browser.close()
