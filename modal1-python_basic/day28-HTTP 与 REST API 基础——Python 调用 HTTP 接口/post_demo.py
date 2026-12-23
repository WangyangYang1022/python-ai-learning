import requests

url = "https://jsonplaceholder.typicode.com/posts"
data={'userId':'9','title':'this is a demo test','body':''}
try:
    response=requests.post(url,json=data,timeout=10)
    print(response.status_code)
    response.raise_for_status()
    print(response.json())

except requests.RequestException as ex:
    print('接口调用失败:',ex)
