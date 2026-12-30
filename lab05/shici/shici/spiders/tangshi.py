# -*- coding: utf-8 -*-
"""案例2：古诗文网唐诗三百首爬取（教材 7.5 节，列表页 + 详情页二级解析）"""
import re
import scrapy
from shici.items import ShiciItem


class TangshiSpider(scrapy.Spider):
    name = "tangshi"
    allowed_domains = ["www.bspider.top"]
    start_urls = ["http://www.bspider.top/gushiwen/"]

    def parse(self, response):
        # 列表页解析：遍历所有包含诗词名称和作者的 span 标签
        for row in response.xpath("//div[@class='typecont']/span"):
            item = ShiciItem()
            item["name"] = row.xpath("a/text()").get()               # 诗词名称
            author = row.xpath("text()").get() or row.xpath("span/text()").get()
            # 作者姓名清洗，去掉括号
            item["author"] = author.replace("(", "").replace(")", "").strip() if author else ""
            # 详情页链接：a 标签的 href 属性
            url = response.urljoin(row.xpath("a/@href").get())
            # 通过 scrapy.Request 发送详情页请求，并用 meta 传递已解析的数据
            yield scrapy.Request(url, meta={"item": item}, callback=self.parse_detail)

    def parse_detail(self, response):
        # 详情页解析：通过 response.meta 接收列表页传递的 Item
        item = response.meta["item"]
        # 诗词正文在 class='contson' 的 div 中，用 string() 提取全部文本
        content = response.xpath("string(//div[@class='contson'])").get()
        if content:
            # 去除换行符与空白字符（\s 为空白字符的正则表达式）
            item["content"] = re.sub(r"\s+", "", content)
        yield item
