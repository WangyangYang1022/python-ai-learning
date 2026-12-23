user = {
    "id": 1001,
    "name": "张三",
    "age": 30
}

# 新增 phone 字段。
user['phone']='123456789'

# 修改 age 为 31。
user['age']=31

# 查询 name。
print(user['name'])

# 删除 id。

del user['id']
print(user)

# user.pop('id')
# print(user)


# 判断 phone 是否存在。
if user.get('phone') is not None:
    print('phone存在')
else:
    print('phone不存在')


print('name' in user)