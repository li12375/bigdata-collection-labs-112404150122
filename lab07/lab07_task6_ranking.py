# -*- coding: utf-8 -*-
"""实践7 任务6：实例——爬取 2026 软科中国大学排名主榜"""
import csv
import os

os.environ["PLAYWRIGHT_BROWSERS_PATH"] = r"D:\ms-playwright"
from playwright.sync_api import sync_playwright

OUT = r"D:\playwright_demo\outputs"
os.makedirs(OUT, exist_ok=True)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto("https://www.shanghairanking.cn/rankings/bcur/2026",
              wait_until="domcontentloaded", timeout=30000)
    page.wait_for_selector("table", timeout=20000)
    page.wait_for_function(
        "() => document.querySelectorAll('table tbody tr').length > 0",
        timeout=20000)
    data = page.evaluate("""() => Array.from(
        document.querySelectorAll('table tbody tr')).map(tr => {
        const td = tr.querySelectorAll('td');
        return { rank: td[0].innerText.trim(),
                 school: td[1].innerText.trim().split('\\n')[0],
                 region: td[2].innerText.trim(),
                 type: td[3].innerText.trim(),
                 score: td[4].innerText.trim() }; })""")
    print("共提取", len(data), "条")
    for d in data[:10]:
        print(d["rank"], d["school"], d["region"], d["type"], d["score"])
    with open(os.path.join(OUT, "软科中国大学排名2026.csv"), "w",
              encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["rank", "school", "region", "type", "score"])
        w.writeheader()
        w.writerows(data)
    print("已保存：软科中国大学排名2026.csv")
    browser.close()
