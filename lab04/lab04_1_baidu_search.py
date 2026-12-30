# -*- coding: utf-8 -*-
"""实验4 任务(1)：Selenium 自动打开百度首页、输入关键词、运行检索并输出检索结果"""
import csv
import time
from urllib.parse import quote
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

KEYWORD = "大数据采集与处理"


def parse_result(driver):
    """解析百度检索结果标题与链接"""
    items = []
    for h3 in driver.find_elements(By.CSS_SELECTOR, "div.result h3")[:10]:
        link = h3.find_element(By.TAG_NAME, "a")
        items.append([h3.text.strip(), link.get_attribute("href")])
    return items


def save_csv(data):
    with open("D:/cxdownload/百度检索结果.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["序号", "结果标题", "链接"])
        for i, (title, url) in enumerate(data, 1):
            w.writerow([i, title, url])
    print("已保存 百度检索结果.csv，共 {} 条".format(len(data)))


def main():
    driver = webdriver.Edge()
    wait = WebDriverWait(driver, 20)
    try:
        # 1. 自动打开百度首页，显式等待搜索框可见后输入关键词
        driver.get("https://www.baidu.com")
        box = wait.until(EC.visibility_of_any_elements_located(
            (By.CSS_SELECTOR, "#chat-textarea, textarea.chat-textarea, input#kw.s_ipt")))[0]
        box.send_keys(KEYWORD)
        box.send_keys(Keys.ENTER)  # 自动运行检索
        time.sleep(2)
        # 若首页表单触发安全验证码，改用新会话直达搜索结果页获取检索结果
        if "安全验证码" in driver.title or "bioc-static" in driver.current_url:
            print("首页检索触发安全验证，改用搜索结果页继续：")
            driver.quit()
            driver = webdriver.Edge()
            driver.get("https://www.baidu.com/s?wd=" + quote(KEYWORD))
            wait = WebDriverWait(driver, 20)
            wait.until(EC.presence_of_element_located((By.ID, "content_left")))
        results = parse_result(driver)
        print("检索关键词：{}，共获取 {} 条结果".format(KEYWORD, len(results)))
        for i, (title, _) in enumerate(results, 1):
            print(i, title)
        save_csv(results)
        driver.save_screenshot("D:/cxdownload/百度检索结果.png")
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
