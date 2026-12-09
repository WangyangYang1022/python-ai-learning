applications = [
    {"id": "A001", "status": 6,'amount':500,'name':'张三'},
    {"id": "A002", "status": 7,'amount':1500,'name':'张六'},
    {"id": "A003", "status": 5,'amount':6000,'name':'李三'},
    {"id": "A004", "status": 7,'amount':4500,'name':'王三'},
]
status_map = {
    5: "不予受理",
    6: "准予批准",
    7: "补正"
}
# 1. 提取所有申请编号。
application_id=map(lambda item:item['id'],applications)
print(list(application_id))
# 2. 提取所有申请金额。
application_amount=map(lambda item:item['amount'],applications)
print(list(application_amount))
# 3. 将数字状态转换为中文状态。
change_status=map(lambda item:
                  {'id':item['id'],
                   'status':status_map.get(item['status'],'未知状态'),
                   'amount':item['amount'],
                   'name':item['name']}
                  ,applications)
print(list(change_status))
# 4. 将申请记录转换为前端展示的数据结构。
# 5. 将所有申请人姓名统一转换为字符串格式。