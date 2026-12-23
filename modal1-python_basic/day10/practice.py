from email.mime import application

application = {
    "application_id": "A20261202001",
    "applicant_name": "张三",
    "age": 30,
    "status": 7,
    "amount": 12000}

# # 新增联系电话。
#
# application['phone']='123456789'
#
# print(f'新增联系电话。。。\n{application}')
#
#
# # 新增申请区县。
# application['quname']='浦东新区'
# print(f'新增申请区县。。。\n{application}')
# # 修改申请状态。
# application['status']=5
# print(f'修改申请状态。。。\n{application}')
#
# # 修改申请金额。
# application['amount']=12001
# print(f'修改申请金额。。。\n{application}')
# # 删除申请年龄。
# del  application['age']
# print(f'删除申请年龄。。。\n{application}')
#
# # 查询申请人姓名。
# a_name=application['applicant_name']
# print(f'查询申请人姓名。。。\n{a_name}')
#
#
# # 使用 get() 查询不存在的审核意见。
# if application.get('yijian') is not None:
#     print(application.get('yijian'))
# else:
#     print('审核意见不存在')

application_keys=application.keys()
print(application_keys)
print(type(application_keys))

application_values=application.values()
print(application_values)
print(type(application_values))

application_items=application.items()
print(application_items)
print(type(application_items))
