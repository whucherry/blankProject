import requests
import time
from tqdm import tqdm
from bs4 import BeautifulSoup

def get_content(target):
    req = requests.get(url=target)
    req.encoding = 'utf-8'
    html = req.text
    bf = BeautifulSoup(html, 'lxml')
    texts = bf.find('div', id='chaptercontent')
    content = texts.text.strip().split('\xa0' * 2)
    return content

if __name__ == '__main__':
    server = 'https://www.quge9.cc/'
    #book_name = '史上最强炼气期.txt'
    book_name = '宿命之环.txt'
    #target = 'https://www.quge9.cc/book/666/'
    target = 'https://www.quge9.cc/book/144683/'
    req = requests.get(url = target)
    req.encoding = 'utf-8'
    html = req.text
    chapter_bs = BeautifulSoup(html, 'lxml')
    #chapters = chapter_bs.find(name='div',attrs={"class":"listmain"})
    chapters = chapter_bs.find(name='div', attrs={"class": "listmain"})
    chapters = chapters.find_all('a')
    for chapter in tqdm(chapters):
        chapter_name = chapter.string
        url = server + chapter.get('href')
        content = get_content(url)
        with open(book_name,'a',encoding='utf-8') as f:
            f.write(chapter_name)
            f.write('\n')
            f.write('\n'.join(content))
            f.write('\n')
