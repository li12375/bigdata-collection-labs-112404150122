# -*- coding: utf-8 -*-
"""Scrapy 设置：house 项目（案例1 贝壳网房源信息爬取）"""

BOT_NAME = "house"
SPIDER_MODULES = ["house.spiders"]
NEWSPIDER_MODULE = "house.spiders"

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
ROBOTSTXT_OBEY = False
CONCURRENT_REQUESTS_PER_DOMAIN = 4
DOWNLOAD_DELAY = 0.3

# 启用 Pipeline，将采集结果保存为 CSV
ITEM_PIPELINES = {
    "house.pipelines.HousePipeline": 300,
}

FEED_EXPORT_ENCODING = "utf-8-sig"
LOG_LEVEL = "INFO"
