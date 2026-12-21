import requests
from bs4 import BeautifulSoup
import re
import json
# import pandas as pd
from lxml import etree
import pymysql
# 通过主页链接获取各省链接
def area():
    headers={
        'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/155.0.0.0 Safari/537.36'
    }
    resp=requests.get('https://www.tianqihoubao.com/',headers=headers).content.decode('utf-8')
    tree=etree.HTML(resp)
    province=tree.xpath('/html/body/div[6]/div[1]/div/div/div/div/a/span/text()')
    pr_link=tree.xpath('/html/body/div[6]/div[1]/div/div/div/div/a/@href')
    # print(province,pr_link)
    print(province[0])
    print(pr_link[1])
    return province,pr_link
# 通过各省链接获取各个地区链接
def country(url):
    headers={
        'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/155.0.0.0 Safari/537.36'
    }
    
    resp=requests.get(url,headers=headers)
    resp=resp.content.decode('utf-8')
    tree = etree.HTML(resp)
    region=tree.xpath('/html/body/form/div/div/div/div/div/div/div/a/span//text()[normalize-space()]')
    links=tree.xpath('/html/body/form/div/div/div/div/div/div/div/a/@href') 
    links=['https://www.tianqihoubao.com/weather/'+x for x in links]
    print(links[0])
    return region,links
# 返回各地区数据
def resp(url):
    headers={
        'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/155.0.0.0 Safari/537.36'
    }
    resp=requests.get(url,headers=headers).content.decode('utf-8')
    tree=etree.HTML(resp)
    date=tree.xpath('/html/body/form/div/div/div/div/table/tr/td/b/a//text()')
    date = [s for x in date if (s := re.sub(r'[\u4e00-\u9fff|（|）|(|)]','',x).strip())]
    print(date)
    weather=tree.xpath('/html/body/form/div[3]/div[6]/div[1]/div/table/tr/td[3]/text()')
    weather=weather[:]
    weather=[x.replace('\xa0','').replace('℃','') for x in weather]
            
    max_temp=tree.xpath('/html/body/form/div[3]/div[6]/div[1]/div/table/tr/td[5]/text()')
    max_temp=[x.replace('\xa0','').replace('℃','') for x in max_temp]
    
    min_temp=tree.xpath('/html/body/form/div[3]/div[6]/div[1]/div/table/tr/td[8]/text()')
    min_temp=[x.replace('\xa0','').replace('℃','') for x in min_temp]
    
    print(date[0],weather[0],max_temp[0],min_temp[0])
    return date,weather,max_temp,min_temp
# 将数据写入数据库
def link(datas,region,links):
    conn=pymysql.connect(
        host='127.0.0.1',
        port=3306,
        user='root',
        password='123456',
        database='test',
        charset='utf8mb4'
    )
    cursor=conn.cursor()
    sql='INSERT INTO links(province,link,region,re_link) VALUES(%s,%s,%s,%s)'
    sql2 = 'INSERT INTO weather(w_date,weather,max_temp,min_temp,region) VALUES(%s,%s,%s,%s,%s)'
    cursor.executemany(sql,datas)
    for x,y in zip(region,links):
         a,b,c,d=resp(y)
         res=[[*item,x] for item in zip(a,b,c,d)]
         cursor.executemany(sql2, res)   
    conn.commit()
    print(x,'写入成功')
    cursor.close()
    conn.close()    


print('开始写入数据')
for pro,url in zip(*area()):
    # print('正在写入',pro,url)
    region,links=country(url)
    # print('城市信息获取成功')
    num=len(region)
    datas=list(zip([pro]*num,[url]*num,region,links))
    link(datas,region,links) 
    

