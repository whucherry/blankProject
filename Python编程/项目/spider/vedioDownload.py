import requests
from bs4 import BeautifulSoup

search_keyword = '葬送的芙莉莲'
search_url = 'https://yhzy.cc/index.php/vod/search.html?wd=%E8%91%AC%E9%80%81%E7%9A%84%E8%8A%99%E8%8E%89%E8%8E%B2&submit=search'
serach_params = {
    'm': 'vod-search'
}
serach_headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
    'Referer': 'https://yhzy.cc/index.php/vod/search.html?wd=%E8%91%AC%E9%80%81%E7%9A%84%E8%8A%99%E8%8E%89%E8%8E%B2&submit=search',
    #'Origin': 'https://yhzy.cc/?ref=ys.urlsdh.com',
    #'Host': 'https://yhzy.cc/?ref=ys.urlsdh.com'
}
serach_datas = {
    'wd': search_keyword,
    'submit': 'search'
}

r = requests.get(url=search_url)
print(r)

r.encoding = 'utf-8'
server = 'https://yhzy.cc/'
search_html = BeautifulSoup(r.text, 'lxml')
#print(search_html)
search_spans = search_html.find_all('span', class_='xing_vb4')
#print(search_spans)
for span in search_spans:
    url = server + span.a.get('href')
    name = span.a.string
    print(name)
    print(url)


