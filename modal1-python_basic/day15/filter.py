numbers = [1, 2, 3, 4, 5, 6, 7, 8]

result = filter(lambda x: x > 4, numbers)
print(type(result))
print(list(result))

applications = [
    {"id": "A001", "status": 6,'amount':500,'name':'张三'},
    {"id": "A002", "status": 7,'amount':1500,'name':'张六'},
    {"id": "A003", "status": 5,'amount':6000,'name':'李三'},
    {"id": "A004", "status": 7,'amount':4500,'name':'王三'},
]
# 1. 筛选状态为6的申请。
result2=filter(lambda item:item['status']==6,applications)
print(list(result2))
# 2. 筛选状态为7的申请。
result3=filter(lambda item:item['status']==7,applications)
print(list(result3))
# 3. 筛选金额大于10000的申请。
result4=filter(lambda item:item['amount']>10000,applications)
print(list(result4))
# 4. 筛选金额在5000～20000之间的申请。
result5=filter(lambda item:5000<=item['amount']<=20000,applications)
print(list(result5))
# 5. 筛选申请人姓名以张开头的申请。
result6=filter(lambda item:item['name'].startswith('张'),applications)
print(list(result6))