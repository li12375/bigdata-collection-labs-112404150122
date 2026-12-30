# -*- coding: utf-8 -*-
"""手机归属地查询：requests + urllib.parse（教材 3.5 节案例2）"""
import requests
from urllib import parse


def get_html(url, path="D:/cxdownload/phone_location.html"):
    # 1. 定义请求信息
    head = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/120.0.0.0 Safari/537.36"
    }
    try:
        # 2. 发送请求并获得响应
        r = requests.get(url, headers=head, timeout=10)
        r.encoding = r.apparent_encoding
        r.raise_for_status()
        # 3. 将响应存储到本地 html
        with open(path, "w", encoding="utf-8") as f:
            f.write(r.text)
        print("成功将响应存储到本地html:", path)
    except Exception as err:
        print("请求失败:", err)


if __name__ == "__main__":
    parm = {
        "mobile": "19552397967",
        "action": "mobile"
    }
    p = parse.urlencode(parm)
    url = "https://www.ip138.com/mobile.asp?" + p
    get_html(url)
