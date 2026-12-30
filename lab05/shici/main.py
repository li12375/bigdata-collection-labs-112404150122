# -*- coding: utf-8 -*-
"""在 PyCharm 中直接运行/断点调试 Scrapy 爬虫（教材 7.5.3 节）"""
from scrapy import cmdline

# 通过命令行执行 scrapy crawl tangshi，便于设置断点调试
cmdline.execute("scrapy crawl tangshi".split())
