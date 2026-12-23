name="张三"
age=33
city="上海"

print(name,age,city,sep="-",end="AAA")


name = "张三"
age = 25
application_type = "道路架空线备案"

result = f"""
申请人：{name}
年龄：{age}
申请类型：{application_type}
"""

print(result)