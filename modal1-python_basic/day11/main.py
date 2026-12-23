applications = [
    {
        "id": "A001",
        "name": "张三",
        "status": 6,
        "amount": 12000
    },
    {
        "id": "A002",
        "name": "李四",
        "status": 7,
        "amount": 8000
    },
    {
        "id": "A003",
        "name": "王五",
        "status": 6,
        "amount": 15000
    },
    {
        "id": "A004",
        "name": "赵六",
        "status": 5,
        "amount": 20000
    },
    {
        "id": "A005",
        "name": "钱七",
        "status": 7,
        "amount": 10000
    },
    {
        "id": "A006",
        "name": "孙八",
        "status": 6,
        "amount": 18000
    },
    {
        "id": "A007",
        "name": "周九",
        "status": 5,
        "amount": 9000
    },
    {
        "id": "A008",
        "name": "吴十",
        "status": 6,
        "amount": 11000
    },
    {
        "id": "A009",
        "name": "郑十一",
        "status": 7,
        "amount": 16000
    },
    {
        "id": "A010",
        "name": "王十二",
        "status": 6,
        "amount": 14000
    }
]

# # 能够输出全部申请记录。
# for application in applications:
#     print(application)
#
#
#
# # 能够输出每条申请的编号、姓名、状态和金额。
# for application in applications:
#     print(application['id'],':',application['name'],':',application['status'],':',application['amount'])
#
#
# # 能够计算申请记录总数。
# print(len(applications))


# 所有批准的申请（status=6）。
# 所有补正的申请（status=7）。
# 所有不予受理的申请（status=5）
# 批准申请：
# A001 张三
# A003 王五
# ...
#
# 补正申请：
# A002 李四
# ...
#
# 不予受理申请：
# A004 赵六
# ...
# pz=[]
# bz=[]
# by=[]
# for application in applications:
#     if application['status'] == 6:
#         pz.append(application)
#     elif application['status'] == 7:
#         bz.append(application)
#     elif application['status'] == 5:
#         by.append(application)
# print("批准申请：\n")
# for application in pz:
#     print(f"{application['id']} {application['name']}\n")
# print("补正申请：\n")
# for application in bz:
#     print(f"{application['id']} {application['name']}\n")
# print("不予受理申请：\n")
# for application in by:
#     print(f"{application['id']} {application['name']}\n")

# 统计：
# - 批准数量。
# - 补正数量。
# - 不予受理数量。
# - 总申请数量。
# alls,bz,by,pz=0,0,0,0
#
# for a in applications:
#     alls+=1
#     if a["status"]==6:
#         pz+=1
#     elif a["status"]==7:
#         bz+=1
#     elif a["status"]==5:
#         by+=1
#
# print(f'总申请数：{alls}')
# print(f'批准数量：{pz}')
# print(f'补正数量：{bz}')
# print(f'不予受理数量：{by}')

# 计算所有申请金额总和。
# all_money=[]
# for application in applications:
#     all_money.append(application["amount"])
# print(f'总金额是：{sum(all_money)}')
#
# # 计算申请平均金额。
# print(f'平均金额是：{((sum(all_money))/len(applications))}')
#
#
# # 找出金额最高的申请。
# n_money=sorted(all_money)
# print(n_money[len(n_money)-1])
#
#
# # 找出金额最低的申请。
#
# print(n_money[0])

sorted_applications = sorted(applications, key=lambda item: item.get('amount',0),reverse=True)
for application in sorted_applications:
    print(f"{application['id']} {application['name']} {application['amount']}")
