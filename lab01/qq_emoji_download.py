# -*- coding: utf-8 -*-
"""QQ表情包图片下载：requests 库基本用法（教材 3.4 节案例1）"""
import requests
import os


def get_image(url, path):
    # 1. 定义请求信息
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/120.0.0.0 Safari/537.36"
    }
    try:
        # 2. 发送请求并获得响应
        r = requests.get(url, headers=headers, timeout=10)
        r.raise_for_status()
        # 3. 将响应图片存储到本地
        save_img(path, r.content)
        print("图片保存成功:", path)
    except Exception as err:
        print("下载失败:", err)


def save_img(path, content):
    """以二进制方式把图片内容保存到本地"""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(content)


if __name__ == "__main__":
    url_list = [
        "https://q1.qlogo.cn/g?b=qq&nk=1904480145&s=100&t=1671617842",
        "https://q1.qlogo.cn/g?b=qq&nk=1904480145&s=100&t=1671617843",
        "https://q1.qlogo.cn/g?b=qq&nk=1904480145&s=100&t=1671617844",
        "https://q1.qlogo.cn/g?b=qq&nk=1904480145&s=100&t=1671617845"
    ]
    for i, u in enumerate(url_list, 1):
        get_image(u, "D:/cxdownload/qq_expr/images/{}.jpg".format(i))
