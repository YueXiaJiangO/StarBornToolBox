#手动或定时运行，抓取数据
import httpx

response = httpx.get('https://promilia.wiki/pet/500258')
response.encoding = 'utf-8'

print(response.status_code)
print(response.text)