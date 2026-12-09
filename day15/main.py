applications = [
    {"id": "A001", "name": "张三", "status": 6, "amount": 12000, "district": "长宁区"},
    {"id": "A002", "name": "李四", "status": 7, "amount": 8000, "district": "静安区"},
    {"id": "A003", "name": "王五", "status": 6, "amount": 15000, "district": "长宁区"},
    {"id": "A004", "name": "赵六", "status": 5, "amount": 5000, "district": "徐汇区"},
    {"id": "A005", "name": "钱七", "status": 6, "amount": 22000, "district": "静安区"},
    {"id": "A006", "name": "孙八", "status": 7, "amount": 18000, "district": "长宁区"},
    {"id": "A007", "name": "周九", "status": 6, "amount": 9000, "district": "徐汇区"},
    {"id": "A008", "name": "吴十", "status": 5, "amount": 3000, "district": "静安区"},
    {"id": "A009", "name": "郑一", "status": 6, "amount": 16000, "district": "长宁区"},
    {"id": "A010", "name": "王二", "status": 7, "amount": 11000, "district": "徐汇区"},
    {"id": "A011", "name": "张三", "status": 6, "amount": 13000, "district": "长宁区"},
    {"id": "A012", "name": "李四", "status": 5, "amount": 7000, "district": "静安区"},
    {"id": "A013", "name": "王五", "status": 6, "amount": 25000, "district": "徐汇区"},
    {"id": "A014", "name": "赵六", "status": 7, "amount": 6000, "district": "长宁区"},
    {"id": "A015", "name": "钱七", "status": 6, "amount": 19000, "district": "静安区"},
    {"id": "A016", "name": "孙八", "status": 5, "amount": 4000, "district": "徐汇区"},
    {"id": "A017", "name": "周九", "status": 6, "amount": 14000, "district": "长宁区"},
    {"id": "A018", "name": "吴十", "status": 7, "amount": 17000, "district": "静安区"},
    {"id": "A019", "name": "郑一", "status": 6, "amount": 21000, "district": "徐汇区"},
    {"id": "A020", "name": "王二", "status": 5, "amount": 10000, "district": "长宁区"},
]
# 筛选已批准申请
approval=filter(lambda item:item['status']==6,applications)
print(list(approval))

approval2=[item for item in applications if item['status']==6]
print(approval2)
print(len(approval2))

# 筛选申请金额大于等于15000的申请。
# 要求使用 filter() 和 lambda。
money_result=filter(lambda item:item['amount']>15000,applications)
print(list(money_result))

# 提取申请编号
# 要求使用 map()：
ids_results=map(lambda item:item['id'],applications)
print(list(ids_results))

# 生成申请状态字典
# 要求使用字典推导式：
status_dict={item['id']:item['status'] for item in applications}
print(status_dict)

# 统计不同区县
# 要求使用集合推导式：
quname_result={item['district'] for item in applications}
print(quname_result)

# 按申请金额降序排列
# 要求使用 sorted()：
amount_down=sorted(applications,key=lambda item:item['amount'],reverse=True)
print(amount_down)