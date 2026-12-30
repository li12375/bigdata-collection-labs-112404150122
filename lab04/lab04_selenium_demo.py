# -*- coding: utf-8 -*-
"""实验4 动态网页爬取：任务(2) 软科中国大学排名翻页 + 任务(3) 登录网站爬取并存储"""
import csv
import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

OUT_DIR = "D:/cxdownload/"


# ========== 一、利用 Selenium 登录网站（任务3） ==========
def login_site(driver, wait):
    driver.get("https://www.saucedemo.com/")
    # 显式等待输入框出现，再按 id 定位并输入账号密码
    wait.until(EC.presence_of_element_located((By.ID, "user-name"))).send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    wait.until(EC.presence_of_element_located((By.CLASS_NAME, "inventory_item")))
    print("登录成功：", driver.title, driver.current_url)
    driver.save_screenshot(OUT_DIR + "登录成功网页截图.png")


# ========== 二、利用 Selenium 解析数据（任务2 + 任务3） ==========
def parse_ranking_page(driver):
    """解析当前页软科排名表格，返回行列表"""
    rows = []
    trs = driver.find_elements(By.CSS_SELECTOR, "table.rk-table tbody tr")
    for tr in trs:
        cols = [c.text.strip() for c in tr.find_elements(By.TAG_NAME, "td")]
        if len(cols) >= 6 and cols[0].isdigit():
            name = cols[1].split("\n")[0].strip()
            rows.append([cols[0], name, cols[2], cols[3], cols[4], cols[5]])
    return rows


def parse_products(driver):
    """解析登录后的商品列表"""
    items = []
    for box in driver.find_elements(By.CLASS_NAME, "inventory_item"):
        name = box.find_element(By.CLASS_NAME, "inventory_item_name").text.strip()
        price = box.find_element(By.CLASS_NAME, "inventory_item_price").text.strip()
        items.append([name, price])
    return items


# ========== 三、数据存储到 CSV 文件 ==========
def save_csv(filename, header, data):
    with open(OUT_DIR + filename, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(data)
    print("已保存 {}：{} 条记录".format(filename, len(data)))


def main():
    options = webdriver.EdgeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1440,900")
    driver = webdriver.Edge(options=options)
    wait = WebDriverWait(driver, 20)

    try:
        # 任务3：登录 -> 解析 -> 存储
        login_site(driver, wait)
        products = parse_products(driver)
        save_csv("selenium商品数据.csv", ["商品名称", "价格"], products)

        # 任务2：软科排名 -> ActionChains 模拟鼠标点击翻页 -> 解析 -> 存储
        driver.get("https://www.shanghairanking.cn/rankings/bcur/2025")
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "table.rk-table tbody tr")))
        ranking = parse_ranking_page(driver)
        page2 = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "li.ant-pagination-item-2")))
        ActionChains(driver).move_to_element(page2).click().perform()  # 模拟鼠标翻页
        time.sleep(1.5)
        ranking += parse_ranking_page(driver)
        driver.save_screenshot(OUT_DIR + "软科排名翻页截图.png")
        save_csv("软科中国排名2025.csv", ["排名", "学校名称", "省份", "类型", "总分", "毕业后薪酬"], ranking)
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
