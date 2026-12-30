#手动或定时运行，抓取数据
import httpx
from selectolax.lexbor import LexborHTMLParser

response = httpx.get('https://promilia.wiki/pet/500258')
response.encoding = response.encoding or 'utf-8'

if response.status_code == 200:
    
    with open("temp.html", mode='w', encoding='utf-8') as f:
        f.write(response.text)
print(response.status_code)
#print(response.text)