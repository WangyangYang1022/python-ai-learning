
"""
政务申请信息录入系统 V1.0
Day 5 综合实战
"""

print("=" * 40)
print("       政务申请信息录入系统")
print("=" * 40)

# 1. 接收申请人信息
applicant_name = input("请输入申请人姓名：")

company_name = input("请输入申请单位：")

phone = input("请输入联系电话：")

# 2. 接收申请信息
application_type = input("请输入申请类型：")

application_count = int(input("请输入申请数量："))

unit_price = float(input("请输入单份申请金额："))

# 3. 计算总金额
total_amount = application_count * unit_price

# 4. 输出申请信息
print("\n" + "=" * 40)
print("             申请信息确认")
print("=" * 40)

print(f"申请人姓名：{applicant_name}")
print(f"申请单位：{company_name}")
print(f"联系电话：{phone}")
print(f"申请类型：{application_type}")
print(f"申请数量：{application_count}")
print(f"单份金额：{unit_price:.2f} 元")
print(f"申请总金额：{total_amount:.2f} 元")

print("=" * 40)
print("       申请信息录入完成！")
print("=" * 40)
