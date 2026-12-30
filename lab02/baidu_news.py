import  requests
from bs4 import BeautifulSoup
import csv
def get_html(url,time=10):  #get请求通用函数，去掉了user-agent简化代码
    try:
        r = requests.get(url, timeout=time)  # 发送请求
        r.encoding = r.apparent_encoding  # 设置返回内容的字符集编码
        r.raise_for_status()  # 返回的状态码不等于200抛出异常
        return r.text  # 返回网页的文本内容
    except Exception as error:
      print(error)
def parser(html): #解析函数
    soup=BeautifulSoup(html,"lxml") #html转换为soup对象
    out_list=[]
    for row in soup.select("#pane-news ul>li"):
       print(row)
       row_list= [row.text.replace(' ','').replace("\n",""),  #新闻标题
                  row.select("a")[0].attrs["href"].replace(' ','').replace("\n","")] #详情链接
       out_list.append(row_list)
    return out_list
def  save_csv(item,path): #数据存储，将list数据写入文件
    with open(path, "a+", newline='',encoding="utf-8") as f: #创建utf8编码文件
        csv_write = csv.writer(f) #创建写入对象
        csv_write.writerows(item) #一次性写入多行
if __name__=="__main__":
    url="http://www.bspider.top/baidunews/"
    html=get_html(url) #获取网页数据
    out_list=parser(html) #解析网页，输出列表数据
    save_csv(out_list,"news3.csv")