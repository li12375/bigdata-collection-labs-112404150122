import  requests
from lxml import etree
import csv
import  pymysql
def get_html(url,time=30):  #get请求通用函数，必须编写请求头添加user-agent
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                          "AppleWebKit/537.36 (KHTML, like Gecko) "
                          "Chrome/80.0.3987.132 Safari/537.36"}
        r = requests.get(url,headers=headers, timeout=time)  # 发送请求
        r.encoding = r.apparent_encoding  # 设置返回内容的字符集编码
        r.raise_for_status()  # 返回的状态码不等于200抛出异常
        return r.text  # 返回网页的文本内容
    except Exception as error:
      print(error)
def parser(html): #解析函数
    doc=etree.HTML(html) #html转换为soup对象
    out_list=[]
    for row in doc.xpath("//div[@id='content']//li"):
        #书名
        title=row.xpath(".//h2/a/text()")[0].strip()
        #评分
        score=row.xpath(".//p[@class='rating']/span[2]/text()")[0].strip()
        #info为作者、出版社、出版日期的列表，通过/分隔
        info=row.xpath(".//p[@class='color-gray']/text()")[0].strip().split("/")
        describe=row.xpath(".//p[3]/text()")[0].strip()
        #初始化行列表row_list
        row_list=[
                  title,  #书名
                  score,  #评分
                  info[0],#作者
                  info[-2],#出版社
                  info[-1],#出版日期
                  describe  #介绍
        ]
        out_list.append(row_list)
    return out_list;
#数据保存为mysql的通用函数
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
        if connect:
            connect.rollback()  # 事务回滚
        print(err)
    finally:
        if cursor:
            cursor.close()
        if connect:
            connect.close()
if __name__ == "__main__":
     url = "http://www.bspider.top/doubanbook/"
     html = get_html(url)  # 获取网页数据
     out_list=parser(html) #解析的数据，列表类型
     parms = {
             "host": "127.0.0.1",
             "user": "root",
             "password": "YOUR_MYSQL_PASSWORD", #本机 MySQL root 密码
             "database": "dbm", #读者数据库名称
             "charset": "utf8mb4",
             "cursorclass": pymysql.cursors.DictCursor}
           #插入的sql语句，注意插入列的顺序和列表保持一致
     sql = "insert into bookinfo(BookName,Score,Autor,Press,Pubdate,describ) " \
      "VALUES(%s,%s,%s,%s,%s,%s)"  # 带占位符的SQL
     save_mysql(sql, out_list, **parms)  # 调用函数，注意**不能省略