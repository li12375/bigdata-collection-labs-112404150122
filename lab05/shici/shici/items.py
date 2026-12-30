# -*- coding: utf-8 -*-
"""定义唐诗三百首数据容器（教材 7.5.3 节：必须继承 scrapy.Item）"""
import scrapy


class ShiciItem(scrapy.Item):
    name = scrapy.Field()       # 诗词名称
    author = scrapy.Field()     # 作者
    content = scrapy.Field()    # 诗词正文
