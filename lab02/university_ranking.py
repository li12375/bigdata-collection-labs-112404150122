import  requests
from bs4 import BeautifulSoup
import csv
def get_html(url,time=3):  #get请求通用函数，去掉了user-agent简化代码
    try:
        r = requests.get(url, timeout=time)  # 发送请求
        r.encoding = r.apparent_encoding  # 设置返回内容的字符集编码
        r.raise_for_status()  # 返回的状态码不等于200抛出异常
        return r.text  # 返回网页的文本内容
    except Exception as error:
      print(error)
def parser(html): #解析函数
    soup=BeautifulSoup(html,"lxml") #html转换为soup对象
    out_list=[] #解析函数输出数据的列表
    for row in soup.select("table>tbody>tr"): #循环遍历tr
        td_html=row.select("td") #获取td
        row_data=[
            td_html[1].text.strip(), #学校名称
            td_html[2].text.strip(), #总分
            td_html[3].text.strip(), #全国排名
            td_html[4].text.strip(),#星级
            td_html[5].text.strip(),#办学层次
        ]
        out_list.append(row_data) #将解析的每行数据插入到输出列表中
    return out_list
def  save_csv(item,path): #数据存储，将list数据写入文件
    with open(path, "w+", newline='',encoding="utf-8") as f: #创建utf8编码文件
        csv_write = csv.writer(f) #创建写入对象
        csv_write.writerows(item) #一次性写入多行
if __name__=="__main__":
    url="http://www.bspider.top/gaosan/"
    html=get_html(url) #获取网页数据
    out_list=parser(html) #解析网页，输出列表数据
    save_csv(out_list,"school.csv") #数据存储