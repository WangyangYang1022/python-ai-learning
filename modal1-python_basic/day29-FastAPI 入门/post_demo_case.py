import requests

base_url = 'http://127.0.0.1:8000/test'

application = {"application_id": 111, "user_name": "张三", "status": 6}

try:
    response_post = requests.post(base_url, json=application, timeout=10)
    response_post.raise_for_status()
    print(response_post.status_code)
    print(response_post.json())


except Exception as ex:
    print(f"{type(ex).__name__}:{ex}")

finally:
    print("post请求已经执行")
