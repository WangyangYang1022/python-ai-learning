# 申请编号：A20261202001
# 申请人：张三
# 年龄：30
# 申请金额：12000
# 状态：7
# 材料：备案申请表、营业执照、书面方案
# 审核结果：需要补正
# 是否提交：False
application={'id':'A20261202001','name':'张三','age':30,'money':12000,'status':7,'files':['备案申请表','营业执照','书面方案'],'result':'需要补正','is_uploaded':False}
# 要求：使用字典键访问和 get() 两种方式
# 申请编号
# print(application['id'])
# print(application.get('id'))
#
# # 申请人姓名
# print(application['name'])
# print(application.get('name'))
#
# # 申请状态
# print(application['status'])
# print(application.get('status'))
# # 审核意见
# print(application['result'])
# print(application.get('result'))
# # 申请材料
# print(application['files'])
# print(application.get('files'))

# 将申请状态从 7 修改为 6。
# application['status']=6
# # 将审核意见修改为审核通过。
# application['result']='审核通过'
# #
# #
# #
# # 将是否提交修改为 True。
# application['is_uploaded']=True
# #
# #
# #
# # 增加申请联系电话。
# application['phone']='123456789'
# #
# #
# #
# # 增加申请区县：长宁区
# application['quanme']='浦东新区'
# print(application)

# 新增一份审批文件。
application['files'].append("新增材料")
print(application['files'])


# 判断是否存在备案申请表。
if "备案申请表" in application['files']:
    print("备案申请表存在")
else:
    print("备案申请表不存在")


# 判断是否存在施工许可证。
if "施工许可证" in application['files']:
    print("施工许可证存在")
else:
    print("施工许可证不存在")


# 输出当前全部材料。
for index in range(len(application['files'])):
    print(f"第{index+1}个文件：{application['files'][index]}")

for key,value in application.items():
    print(key,":",value)