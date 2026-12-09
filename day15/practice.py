# number=[1,2,3,4,5,6,7,8,9]
# n_number=[num*3 for num in number]
# print(n_number)
#
# new_number=[number for number in number if number % 2==0]
# print(new_number)
#
# applications = [
#     {"id": "A001", "name": "张三", "status": 6},
#     {"id": "A002", "name": "李四", "status": 7},
#     {"id": "A003", "name": "王五", "status": 6},
#     {"id": "A004", "name": "赵六", "status": 5},
# ]
# # 现在需要筛选所有已经批准的申请。 status=6
# new_applications=[application for application in applications if application['status']==6]
# print(new_applications)
#
# new_applications2=[app for app in applications if app['status']==6]
# print(new_applications2)
# applications = [
#     {"id": "A001", "status": 6, "amount": 12000},
#     {"id": "A002", "status": 7, "amount": 8000},
#     {"id": "A003", "status": 6, "amount": 15000},
#     {"id": "A004", "status": 5, "amount": 20000},
# ]
# # 筛选状态为6，并且申请金额大于10000的申请
# new_applications=[app for app in applications if app['status']==6 and app['amount']>10000]
# print(new_applications)


applications = [
    {"id": "A001", "name": "张三", "status": 6},
    {"id": "A002", "name": "李四", "status": 7},
    {"id": "A003", "name": "王五", "status": 6},
]
ids=[app['id'] for app in applications]

name=[app['name'] for app in applications]

status=[app['status'] for app in applications]
print(ids)
print(name)
print(status)
