# -*- coding: utf-8 -*-
"""Scrapy 设置：shici 项目（案例2 古诗文网唐诗三百首爬取）"""

BOT_NAME = "shici"
SPIDER_MODULES = ["shici.spiders"]
NEWSPIDER_MODULE = "shici.spiders"

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
ROBOTSTXT_OBEY = False
CONCURRENT_REQUESTS_PER_DOMAIN = 8
DOWNLOAD_DELAY = 0.1

# 启用 Pipeline，将采集结果保存为 CSV
ITEM_PIPELINES = {
    "shici.pipelines.ShiciPipeline": 300,
}

FEED_EXPORT_ENCODING = "utf-8-sig"
LOG_LEVEL = "INFO"
