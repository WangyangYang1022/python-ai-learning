applications = [
    {"id": "A001", "status": 6,'amount':500,'name':'张三'},
    {"id": "A002", "status": 7,'amount':1500,'name':'张六'},
    {"id": "A003", "status": 5,'amount':6000,'name':'李三'},
    {"id": "A004", "status": 7,'amount':4500,'name':'王三'},
]
# 1. 按申请金额升序排列。
money_down=sorted(applications,key=lambda item:item['amount'])
print(money_down)
# 2. 按申请金额降序排列。
money_up=sorted(applications,key=lambda item:item['amount'],reverse=True)
print(money_up)
# 3. 按申请状态升序排列。
status_up=sorted(applications,key=lambda  item:item['status'])
print(status_up)
# 4. 按申请人姓名进行排序。
name_order=sorted(applications,key=lambda item:item['name'])
print(name_order)
# 5. 按申请状态升序、申请金额降序进行组合排序。
status_up_money_down=sorted(applications,key=lambda item:(item['status'],-item['amount']))
print(status_up_money_down)