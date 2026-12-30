# -*- coding: utf-8 -*-
"""在 PyCharm 中直接运行/断点调试 Scrapy 爬虫（教材 7.4.3 节第 5 步）"""
from scrapy import cmdline

# 通过命令行执行 scrapy crawl shells，便于设置断点调试
cmdline.execute("scrapy crawl shells".split())
