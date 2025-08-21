import requests
from bs4 import BeautifulSoup
import ffmpy3

#从解析页下载视频
detail_url = 'https://yhzy.cc//index.php/vod/detail/id/95799.html'
r = requests.get(url = detail_url)
r.encoding = 'utf-8'
detail_bf = BeautifulSoup(r.text, 'lxml')
num = 1
serach_res = {}
for each_url in detail_bf.find_all('input'):
    if 'm3u8' in each_url.get('value'):
        url = each_url.get('value')
        if url not in serach_res.keys():
            serach_res[url] = num
        print('第%03d集:' % num)
        print(url)
        num += 1

ffmpy3.FFmpeg(inputs={'https://vod12.xmyysw.com/20230930/KqpKM4qwp43/index.m3u8': None}, outputs={'第001集.mp4':None}).run()
