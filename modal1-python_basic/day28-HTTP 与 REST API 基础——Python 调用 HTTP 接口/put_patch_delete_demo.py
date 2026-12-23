import requests

base_url='https://jsonplaceholder.typicode.com/posts/1'
json_data={"userId1":1,"title":"新标题","id":1,"body":"新body"}

put_response=requests.put(base_url,json_data,timeout=10)
print("put:",put_response.status_code)
print("put:",put_response.json())


patch_response=requests.patch(base_url,{"title":"只修改title"},timeout=10)
print("patch:",patch_response.status_code)
print("patch:",patch_response.json())

delete_response=requests.delete(base_url,data={"userId":4},timeout=10)
print("delete:",delete_response.status_code)
print("delete:",delete_response.json())
