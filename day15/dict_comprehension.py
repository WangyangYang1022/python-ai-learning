# numbers = [1, 2, 3, 4, 5]
# result={index:index*2 for index in numbers}
# print(result)
from unittest import result

# applications = [
#     {"id": "A001", "name": "张三", "status": 6},
#     {"id": "A002", "name": "李四", "status": 7},
#     {"id": "A003", "name": "王五", "status": 5},
# ]
#
# target_result= {item['id']:item['name'] for item in applications}
# print(target_result)


applications = [
    {"id": "A001", "status": 6, "amount": 12000,'name':'zs'},
    {"id": "A002", "status": 7, "amount": 8000,'name':'zs2'},
    {"id": "A003", "status": 6, "amount": 15000,'name':'zs3'},
    {"id": "A004", "status": 5, "amount": 10000,'name':'zs4'},
    {"id": "A005", "status": 7, "amount": 20000,'name':'zs5'},
    {"id": "A006", "status": 5, "amount": 20000,'name':'zs6'},
    {"id": "A007", "status": 6, "amount": 23000,'name':'zs7'},
    {"id": "A008", "status": 6, "amount": 240000,'name':'zs8'},
    {"id": "A009", "status": 5, "amount": 16000,'name':'zs9'},
    {"id": "A010", "status": 5, "amount": 20000,'name':'zs11'},
]
# 1. 将申请编号作为key，申请人姓名作为value。
result={item['id']:item['name'] for item in applications}
print(result)
# 2. 将申请编号作为key，申请状态作为value。
result2={item['id']:item['status'] for item in applications}
print(result2)
# 3. 只保留状态为6的申请。
result3={item['id']:item['status'] for item in applications if item['status']==6}
print(result3)
# 4. 只保留金额大于10000的申请。
result4={item['id']:item['status'] for item in applications if item['amount']>10000}
print(result4)