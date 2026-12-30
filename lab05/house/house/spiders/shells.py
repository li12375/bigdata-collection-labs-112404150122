# -*- coding: utf-8 -*-
"""案例1：贝壳网房源信息爬取（教材 7.4 节）"""
import re
import scrapy
from house.items import ShellsItem


class ShellsSpider(scrapy.Spider):
    name = "shells"                       # 爬虫名称，scrapy crawl 时必须一致
    allowed_domains = ["www.bspider.top"]  # 允许抓取的域名范围
    # 分页规律：/fangke/pg1、pg2 ...，此处采集前 5 页（可改为 range(1, 198) 全量）
    start_urls = [f"http://www.bspider.top/fangke/pg{i}" for i in range(1, 6)]

    def parse(self, response):
        # 使用 XPath 定位所有房产列表 li 节点
        for row in response.xpath("//ul[@class='resblock-list-wrapper']/li"):
            item = ShellsItem()  # 初始化容器必须放在循环内
            # 楼盘名称：div/div[1]/a 的文本
            item["house"] = row.xpath("div/div[1]/a/text()").get().strip()
            # 楼盘地址：div/div[1]/a 的 title 属性
            item["address"] = row.xpath("div/div[1]/a/@title").get().strip()
            # 均价：div/div[4]/div[1]，用 string() 取字符串后去除空白字符
            price = row.xpath("string(div/div[4]/div[1])").get()
            item["price"] = re.sub(r"\s+", "", price) if price else ""
            # 总价：div/div[4]/div[2] 的文本，去掉首尾空白
            total = row.xpath("div/div[4]/div[2]/text()").get()
            item["total"] = total.strip() if total else ""
            yield item
