# -*- coding: utf-8 -*-
"""定义贝壳网房源数据容器（教材 7.4.3 节：必须继承 scrapy.Item）"""
import scrapy


class ShellsItem(scrapy.Item):
    house = scrapy.Field()      # 楼盘名称
    address = scrapy.Field()    # 地址
    price = scrapy.Field()      # 均价
    total = scrapy.Field()      # 总价
