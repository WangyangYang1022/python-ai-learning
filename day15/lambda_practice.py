# 1. 使用 lambda 计算两个数相加。
add=lambda a,b:a+b
add_result=add(10,20)
print(add_result)
print(type(add))
# 2. 使用 lambda 计算申请金额的5%。
per=lambda a:a*0.05
per_result=per(100)
print(per_result)
# 3. 使用 lambda 判断申请金额是否大于10000。
pd=lambda a:a>10000
panduan_result=pd(2000)
print(panduan_result)
# 4. 使用 lambda 提取申请人的姓名。
getname=lambda application:application['name']
application={'name':'zs','age':25}
getname_result=getname(application)
print(getname_result)
# 5. 使用 lambda 获取申请数据中的申请编号。