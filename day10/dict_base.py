# demo_dict={"name":"张三","age":18,"sex":"male"}
# print(demo_dict)
#
# print(type(demo_dict))

# application = {
#     "application_id": "A20261202001",
#     "applicant_name": "张三",
#     "age": 30,
#     "status": 7,
#     "amount": 12000
# }
#
# print(application["age"])
#
# for key in application.keys():
#     print(application[key])

# 直接会报错
# print(application["phone"])

# 不报错 不存在返回None
# print(application.get("phone"))
#
# print(application.get('phone','手机号不存在'))
#
# if application.get('phone') is None:
#     application['phone']='123456789'
# else:
#     application['phone']='987654321'
# print(application)


application = {
    "application_id": "A20261202001",
    "applicant_name": "张三",
    "age": 30,
    "status": 7,
    "amount": 12000
}

# del 删除字段内容
# del application['phone']
# print(application)

# pop删除字段内容
# application.pop("phone")
# print(application)

# if application.get('phone') is not None:
#     del application['phone']
#     print(application)
# else:
#     print("电话内容不存在，无法删除")
print(application)
application.popitem()
print(application)