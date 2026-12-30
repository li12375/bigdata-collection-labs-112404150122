# -*- coding: utf-8 -*-
"""实践7 任务1：Playwright 安装验证与 Chromium 内核目录确认"""
import os
from importlib.metadata import version

os.environ["PLAYWRIGHT_BROWSERS_PATH"] = r"D:\ms-playwright"
from playwright.sync_api import sync_playwright

print("=== 任务1：Playwright 安装与配置验证 ===")
print("playwright 版本：", version("playwright"))
print("内核目录环境变量：", os.environ["PLAYWRIGHT_BROWSERS_PATH"])
with sync_playwright() as p:
    exe = p.chromium.executable_path
    print("Chromium 可执行文件：", exe)
    print("内核文件是否存在：", os.path.exists(exe))
kernels = [d for d in os.listdir(os.environ["PLAYWRIGHT_BROWSERS_PATH"])
           if d.startswith("chromium")]
print("已安装内核目录：", kernels)
