# -*- coding: utf-8 -*-
"""案例1 数据存储：通过 Pipeline 将房源数据保存到 CSV 文件"""
import csv
from itemadapter import ItemAdapter


class HousePipeline:
    def open_spider(self):
        self.file = open("D:/cxdownload/house/house.csv", "w", newline="", encoding="utf-8-sig")
        self.writer = csv.writer(self.file)
        self.writer.writerow(["楼盘名称", "地址", "均价", "总价"])
        self.count = 0

    def process_item(self, item):
        data = ItemAdapter(item)
        self.writer.writerow([data.get("house"), data.get("address"),
                              data.get("price"), data.get("total")])
        self.count += 1
        return item

    def close_spider(self):
        self.file.close()
        print("Pipeline 已保存 {} 条房源数据到 house.csv".format(self.count))
