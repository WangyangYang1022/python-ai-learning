import requests

base_url='https://jsonplaceholder.typicode.com/not_exist'
try:

    response_get=requests.get(base_url,timeout=10)
    response_get.raise_for_status()
except requests.Timeout as ex:
    print("连接超时",ex)
except requests.ConnectionError as ex:
    print("连接出错",ex)
except requests.JSONDecodeError as ex:
    print("Json解析异常，",ex)
finally:
    print("接口调用结束")
