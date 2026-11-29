# a=10
# b=3
# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)
# print(a//b)
# print(a%b)
# print(a**b)
#
# total_day=10
# user_days=6
# remaining_days=total_day-user_days
# print(f"剩余天数：{remaining_days}")
# print(f"剩余天数：{total_day-user_days}")

# age=25
# print(age==33)
# print(age>33)
# print(age<33)
# print(age>=33)
# print(age<=33)
# print(age!=33)
#
# money=1000000
# print(age>33 and money>100)
# print(age>33 or money>100)
# print(not age>33)

age=33
cords=130
other=7
if age<40 and cords>=120 and other>5:
    print("申请通过")
else:
    print("申请不通过")

str_status="待提交"
strs=["待提交","已提交","待审核","审核中"]
if str_status in strs:
    print("流程中")
else:
    print("未查到信息")


name="中华人民共和国万岁，中国共产党万岁"
print("万岁" in name)
print("万岁了" in name)
