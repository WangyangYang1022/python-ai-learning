import json

from pathlib import Path

# json_data = """[
#     {"application_id": "A001", "application_name": "张三", "status": 5, "file": ["a.pdf", "b.pdf"]},
#     {"application_id": "A002", "application_name": "李四", "status": 5, "file": ["a.pdf", "b.pdf","c.pdf"]},
#     {"application_id": "A003", "application_name": "王五", "status": 6, "file": ["a.pdf", "b.pdf","D.PDF"]},
#     {"application_id": "A004", "application_name": "赵六", "status": 5, "file": ["a.pdf", "b.pdf"]},
#     {"application_id": "A005", "application_name": "田七", "status": 7, "file": ["a.pdf", "b.pdf"]}
# ]"""
#
#
# json_to_dict=json.loads(json_data)
#
# for application in json_to_dict:
#     print(application)
#     print(f"ID:{application.get('application_id','未知ID')},姓名：{application.get('application_name','位置名字')}")
#
# dict_to_json=json.dumps(json_to_dict,ensure_ascii=False,indent=2)
# print(dict_to_json)
# print(type(dict_to_json))

DATA_Path=Path('__file__').resolve().parent / 'data_day19'
DATA_Path.mkdir(parents=True,exist_ok=True)

FILE_PATH=DATA_Path / 'myapplication.json'

FILE_PATH.touch(exist_ok=True)

# with FILE_PATH.open('w',encoding='utf-8') as file:
#     json.dump(json_to_dict,file,ensure_ascii=False,indent=2)

with FILE_PATH.open('r',encoding='utf-8') as file:
    json_str=json.load(file)

print(json_str)
for stra in json_str:
    print(stra)
    print(type(stra))
print(type(json_str))





