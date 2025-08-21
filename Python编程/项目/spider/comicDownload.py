import requests
from bs4 import BeautifulSoup
from urllib.request import urlretrieve

target_url = "https://www.miaoshangmanhua.com/comic/3407.html"
r = requests.get(url=target_url)
bs = BeautifulSoup(r.text, 'html.parser')
list_con_li = bs.find('div', class_="cy_plist")
comic_List = list_con_li.find_all('a')
chapter_names = []
chapter_urls = []
for i in comic_List:
    href = i.get('href')
    name = i.text
    chapter_names.insert(0, name)
    chapter_urls.insert(0, href)

#print(chapter_names)
#print(chapter_urls)

#非动态加载

dn_url = 'https://pic1.imgpicmh.com/images/14/823/75ad4f521a1a28466c834b78d4640242.jpg'
urlretrieve(dn_url,'1.jpg')