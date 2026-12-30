# -*- coding: utf-8 -*-
"""实验4 任务(2)：Selenium + ActionChains 模拟鼠标翻页爬取软科中国大学排名"""
import csv
import time
from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def parse_page(driver):
    """解析当前页排名表格，返回行列表"""
    rows = []
    for tr in driver.find_elements(By.CSS_SELECTOR, "table.rk-table tbody tr"):
        cols = [c.text.strip() for c in tr.find_elements(By.TAG_NAME, "td")]
        if len(cols) >= 6 and cols[0].isdigit():
            rows.append([cols[0], cols[1].split("\n")[0].strip(),
                         cols[2], cols[3], cols[4], cols[5]])
    return rows


def save_csv(filename, data):
    """将数据存储到 CSV 文件"""
    with open(filename, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["排名", "学校名称", "省份", "类型", "总分", "毕业后薪酬"])
        writer.writerows(data)
    print("已保存 {}，共 {} 条记录".format(filename, len(data)))


def main():
    driver = webdriver.Edge()
    wait = WebDriverWait(driver, 20)
    try:
        driver.get("https://www.shanghairanking.cn/rankings/bcur/2025")
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "table.rk-table tbody tr")))
        ranking = parse_page(driver)
        # 模拟鼠标点击“第2页”，实现翻页
        page2 = wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, "li.ant-pagination-item-2")))
        ActionChains(driver).move_to_element(page2).click().perform()
        time.sleep(1.5)
        ranking += parse_page(driver)
        driver.save_screenshot("D:/cxdownload/软科排名翻页截图.png")
        save_csv("D:/cxdownload/软科中国排名2025.csv", ranking)
    finally:
        driver.quit()


if __name__ == "__main__":
    main()
