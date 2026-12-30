# -*- coding: utf-8 -*-
"""实践7 任务4：页面截图与页面信息获取"""
import os

os.environ["PLAYWRIGHT_BROWSERS_PATH"] = r"D:\ms-playwright"
from playwright.sync_api import sync_playwright

OUT = r"D:\playwright_demo\outputs"
os.makedirs(OUT, exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page(viewport={"width": 1280, "height": 800})
    page.goto("https://www.baidu.com")
    try:
        page.wait_for_load_state("networkidle", timeout=10000)
    except Exception:
        pass
    page.screenshot(path=os.path.join(OUT, "baidu_full.png"), full_page=True)  # 整页截图
    print("页面标题：", page.title())
    print("当前 URL：", page.url)
    print("页面源码长度：", len(page.content()))

    for sel in ["#chat-submit-button", "#su", "#kw", "#s-top-left"]:
        loc = page.locator(sel)
        print("选择器", sel, "命中数量：", loc.count(),
              "可见：", loc.first.is_visible() if loc.count() else False)
    btn = page.locator("#s-top-left")  # 选用可见的导航栏作为元素截图目标
    if btn.count() and btn.first.is_visible():
        btn.first.screenshot(path=os.path.join(OUT, "baidu_btn.png"),
                             timeout=10000)  # 元素截图
        print("元素截图已保存：baidu_btn.png")
    print("整页截图已保存：baidu_full.png")
    browser.close()
