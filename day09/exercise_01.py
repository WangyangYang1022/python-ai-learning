# 创建一个包含 5 种必需审批材料的元组。
files=('a','b','c','d','e')


# 输出元组的数据类型。
print(type(files))

# 输出元组的长度。
print(len(files))

# 获取第一个材料。
print(files[0])

# 使用 for 循环遍历所有材料。
for file in files:
    print(file)

# 创建一个单元素元组。
sing_tuple=('test',)

# 尝试修改元组中的元素，观察错误。

files[0]="AA"