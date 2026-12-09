# 1. 创建10条申请数据。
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
# 2. 筛选所有状态为6的申请。
new_status=[app for app in applications if app['status']==6]
print(new_status)
# 3. 筛选申请金额大于10000的申请。
new_amount=[app for app in applications if app['amount']>10000]
print(new_amount)
# 4. 提取所有申请编号。
new_ids=[app['id'] for app in applications]
print(new_ids)
# 5. 提取所有申请人姓名。
new_name=[app['name'] for app in  applications]
print(new_name)
# 6. 筛选状态为7并且金额大于5000的申请
new_money=[app for app in applications if app['status']==7 and app['amount']>5000]
print(new_money)