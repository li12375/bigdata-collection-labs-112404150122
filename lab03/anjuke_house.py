import requests, time
from urllib.parse import urljoin
from lxml import etree
import csv, pymysql

BASE_URL = "http://www.bspider.top/anjuke/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/80.0.3987.132 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "zh-CN,zh;q=0.9",
}
session = requests.Session()
session.headers.update(HEADERS)


def get_html(url, time_out=30, retries=3):  # get请求通用函数，带失败重试
    for i in range(1, retries + 1):
        try:
            r = session.get(url, timeout=time_out)  # 发送请求
            r.raise_for_status()  # 返回的状态码不等于200抛出异常
            r.encoding = r.apparent_encoding or "utf-8"  # 设置返回内容的字符集编码
            html = r.text
            if "访问验证" in html and "property" not in html:
                print("触发了访问验证（反爬），本次跳过:", url)
                return None
            return html
        except Exception as error:
            print("第{}次请求失败 {} : {}".format(i, url, error))
            if i < retries:
                time.sleep(2 * i)  # 失败后稍等再重试
    return None  # 明确返回 None，由调用方判断


out_list = []


def parser(html):  # 解析函数，返回下一页URL，不再自己递归
    if not html:  # 关键：避免 None 传入 etree.HTML 导致 TypeError
        print("页面内容为空，跳过解析")
        return None
    doc = etree.HTML(html)
    if doc is None:
        return None
    for row in doc.xpath("//div[@class='property']"):
        title = row.xpath("a//h3/text()")[0].strip()  # 卖点标题
        # 房屋户型|建筑面积|所在楼层|建造年代
        info = row.xpath("string(./a//*[@class='property-content-info'])")
        # 去掉房屋信息中多余的空格和换行符
        info = info.replace(" ", "").replace("\n\n", "\n").split("\n")
        # 以下按照顺序为楼盘，地址，价格
        hourse = row.xpath("a//*[@class='property-content-info-comm-name']/text()")[0]
        address = row.xpath("string(./a//*[@class='property-content-info-comm-address'])")
        price = row.xpath("a//*[@class='property-price-average']/text()")[0]
        price = price.replace(" ", "")
        row_list = [title,    # 卖点标题
                    hourse.strip(),  # 楼盘
                    address.strip(),  # 地址
                    info[0] if len(info) >= 1 else "",  # 房屋户型
                    info[1] if len(info) >= 2 else "",  # 建筑面积
                    info[3] if len(info) >= 4 else "",  # 所在楼层
                    info[4] if len(info) >= 5 else "",  # 建造年代
                    price  # 房价
                    ]
        out_list.append(row_list)
    # 查找下一页按钮的href属性
    ele_next = doc.xpath("//*[@class='next  next-active']/@href")
    if ele_next and ele_next[0].startswith("?page="):
        return urljoin(BASE_URL, ele_next[0])  # 返回绝对URL，交给主循环请求
    return None


# 数据存储mysql通用函数
def save_mysql(sql, val, **dbinfo):
    connect = None
    cursor = None
    try:
        connect = pymysql.connect(**dbinfo)  # 创建数据库链接
        cursor = connect.cursor()  # 获取游标对象
        cursor.executemany(sql, val)  # 执行多条SQL
        connect.commit()  # 事务提交
        print("成功写入 {} 条记录".format(len(val)))
    except Exception as err:
        print(err)
        if connect:
            connect.rollback()  # 事务回滚
    finally:
        if cursor:
            cursor.close()
        if connect:
            connect.close()


if __name__ == "__main__":
    url = BASE_URL
    for page in range(1, 101):  # 限制最大页数，防止意外死循环
        html = get_html(url)  # 发送请求
        if html is None:
            print("第 {} 页获取失败，停止抓取".format(page))
            break
        next_url = parser(html)  # 数据解析、获取下一页地址
        if not next_url:
            print("没有下一页，抓取结束，共采集 {} 条".format(len(out_list)))
            break
        url = next_url
        time.sleep(1)  # 控制请求频率，降低被限流概率

    if out_list:
        parms = {
            "host": "127.0.0.1",
            "user": "root",
            "password": "YOUR_MYSQL_PASSWORD",  # 本机 MySQL root 密码
            "database": "dbm",    # 新版本 pymysql 用 database 代替已弃用的 db
            "charset": "utf8mb4",
            "cursorclass": pymysql.cursors.DictCursor}
        sql = "INSERT into houseinfo(Title,House,Address,Struct,Area,Floor,MakeTime,price) " \
              "VALUES(%s,%s,%s,%s,%s,%s,%s,%s)"  # 带占位符的SQL
        save_mysql(sql, out_list, **parms)  # 调用函数，注意**不能省略
