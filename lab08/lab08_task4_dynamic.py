# -*- coding: utf-8 -*-
"""实践8（教材实践10） 任务四：动态渲染页面等待、滚动加载、增量爬取与 CSV 保存"""
import csv
import os

os.environ["PLAYWRIGHT_BROWSERS_PATH"] = r"D:\ms-playwright"
from playwright.sync_api import sync_playwright

OUT = r"D:\playwright_demo\outputs"
os.makedirs(OUT, exist_ok=True)


def count_imgs(pg):
    """按图片实际渲染尺寸过滤图标与 logo，只统计有效大图"""
    return pg.evaluate("""() => Array.from(document.querySelectorAll('img'))
        .filter(i => i.naturalWidth >= 200 && i.naturalHeight >= 150).length""")


with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page(viewport={"width": 1280, "height": 800})

    # 第一部分：百度图片滚动加载
    print("=== 1. 滚动加载（百度图片）===")
    page.goto("https://image.baidu.com/search/index?tn=baiduimage&word=风景",
              wait_until="domcontentloaded", timeout=30000)
    page.wait_for_timeout(3000)
    before = count_imgs(page)
    for _ in range(3):
        page.mouse.wheel(0, 1500)
        page.wait_for_timeout(2000)
    after = count_imgs(page)
    print("滚动前有效大图：", before, "滚动后：", after, "增量：", after - before)

    # 第二部分：电影列表站增量爬取（.el-card 为卡片单位）
    print("=== 2. 增量爬取（ssr1.scrape.center）===")
    page.goto("https://ssr1.scrape.center/", wait_until="domcontentloaded", timeout=30000)
    page.wait_for_load_state("networkidle", timeout=25000)
    page.wait_for_selector(".el-card h2", timeout=20000)

    movies, seen = [], set()
    page_no = 1
    while True:
        cards = page.locator(".el-card")
        for i in range(cards.count()):
            c = cards.nth(i)
            name = c.locator("h2").inner_text().strip()
            score = c.locator("p.score").inner_text().strip()
            if name not in seen:
                seen.add(name)
                movies.append([name, score])
        print("第", page_no, "页采集完成，累计不重复条目：", len(movies))
        nxt = page.locator(".el-pagination .btn-next")
        if nxt.count() == 0 or not nxt.is_enabled():
            break
        first = page.locator(".el-card h2").first.inner_text().strip()
        nxt.click()
        # 翻页后等待首条标题发生变化，而不是重新等 .el-card 出现
        page.wait_for_function(
            "prev => document.querySelector('.el-card h2').innerText.trim() !== prev",
            arg=first, timeout=15000)
        page_no += 1

    print("共采集", len(movies), "条")
    for row in movies[:5]:
        print(row)
    csv_path = os.path.join(OUT, "movies.csv")
    with open(csv_path, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["书名", "评分"])
        w.writerows(movies)
    print("已保存：", csv_path)
    browser.close()
