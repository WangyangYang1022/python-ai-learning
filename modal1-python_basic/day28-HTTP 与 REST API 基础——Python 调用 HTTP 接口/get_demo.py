import requests

# 测试requests是否已经安装成功
# requests_version = requests.__version__
#
# print(requests_version)
# print('requests请求已完成')

# 测试url
url='https://jsonplaceholder.typicode.com/todos/1'

get_request=requests.get(url,timeout=10)

# 获取响应状态
response_code=get_request.status_code
print(response_code)

# get_request.raise_for_status()

# 获取响应结果
data=get_request.json()
print(data)

url_params='https://jsonplaceholder.typicode.com/todos'
params={'userId':1}
headers={'accept':'application/json'}

response_params=requests.get(url_params,params=params,headers=headers,timeout=100)
print(response_params.status_code)
print(response_params.json())
print(response_params.text)


