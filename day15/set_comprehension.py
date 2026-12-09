numbers = [1, 2, 2, 3, 3, 4, 5]
print(type(numbers))

result={nu for nu in numbers}
print(result)

applications = [
    {"id": "A001", "status": 6, "amount": 12000,'name':'zs','quname':'浦东1'},
    {"id": "A002", "status": 7, "amount": 8000,'name':'zs2','quname':'浦东2'},
    {"id": "A003", "status": 6, "amount": 15000,'name':'zs3','quname':'浦东3'},
    {"id": "A004", "status": 5, "amount": 10000,'name':'zs4','quname':'浦东4'},
    {"id": "A005", "status": 7, "amount": 20000,'name':'zs5','quname':'浦东1'},
    {"id": "A006", "status": 5, "amount": 20000,'name':'zs6','quname':'浦东2'},
    {"id": "A007", "status": 6, "amount": 23000,'name':'zs7','quname':'浦东3'},
    {"id": "A008", "status": 6, "amount": 240000,'name':'zs8','quname':'浦东4'},
    {"id": "A009", "status": 5, "amount": 16000,'name':'zs9','quname':'浦东1'},
    {"id": "A010", "status": 5, "amount": 20000,'name':'zs11','quname':'浦东3'},
]



# 1. 从申请数据中提取所有状态。
status={st['status'] for st in applications}
print(status)

# 2. 提取所有不同的申请人所属区县。
quname_result={item['quname'] for item in applications}
print(quname_result)

# 3. 提取所有不同的申请材料类型
file_result ={item['file'] for item in applications}
print(file_result)