# 5：不予受理
# 6：准予批准
# 7：补正
applications = [
    {"id": "A001", "status": 6},
    {"id": "A002", "status": 7},
    {"id": "A003", "status": 5},
    {"id": "A004", "status": 6},
    {"id": "A005", "status": 7},
    {"id": "A006", "status": 6},
    {"id": "A007", "status": 5}
]

# 功能一：遍历所有申请
for app in applications:
    # print(f"{app['id']}: {app['status']}==5?'不予受理':{app['status']}==6?'准予批准':'补正'")
    if app["status"]==5:
        print(f"{app['id']}: "+"不予受理")
    elif app["status"]==6:
        print(f"{app['id']}: " + "准予批准")
    else:
        print(f"{app['id']}: " + "补正")


#
# 输出每一条申请的编号和状态。
#
# 功能二：统计总申请数量
print(f"总申请数量为：{len(applications)}")
#
# 使用计数器。
#
# 功能三：统计不同审批状态的数量
#
# 分别统计：
# - 准予批准数量。
# - 补正数量。
# - 不予受理数量。
b_status=0
z_status=0
bz_status=0
for app in applications:
    if app["status"]==5:
        b_status+=1
    elif app["status"]==6:
        z_status+=1
    else:
        bz_status+=1
print(f"不予受理量：{b_status}")
print(f"准予量：{z_status}")
print(f"补正量：{bz_status}")
# 功能四：查找第一条补正申请


for app in applications:
    if app["status"]==7:
        print(f"这是第一条补正申请：id是：{app['id']}")
        break

# 找到后使用 break 结束查找。
#
# 功能五：跳过不予受理申请

#
# 使用 continue 跳过状态为 5 的申请。

for app in applications:
    if app["status"]==5:
        continue
    print(f"{app['id']}: {app['status']}")
