# -*- coding: utf-8 -*-
"""案例2 数据存储：通过 Pipeline 将唐诗三百首保存到 CSV 文件"""
import csv
from itemadapter import ItemAdapter


class ShiciPipeline:
    def open_spider(self):
        self.file = open("D:/cxdownload/shici/ts.csv", "w", newline="", encoding="utf-8-sig")
        self.writer = csv.writer(self.file)
        self.writer.writerow(["author", "content", "name"])
        self.count = 0

    def process_item(self, item):
        data = ItemAdapter(item)
        self.writer.writerow([data.get("author"), data.get("content"), data.get("name")])
        self.count += 1
        return item

    def close_spider(self):
        self.file.close()
        print("Pipeline 已保存 {} 首诗词到 ts.csv".format(self.count))
