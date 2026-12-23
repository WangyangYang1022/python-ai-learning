materials = ["申请表", "营业执照", "书面方案"]

application = ("A001", "张三", 7)

applicant_name = "张三"

application_info = {
    "id": "A001",
    "name": "张三",
    "status": 7
}

# 使用 for 遍历列表。
for material in materials:
    print(material)


# 使用 for 遍历元组。
for applica in application:
    print(applica)


# 使用 for 遍历字符串。
for char in applicant_name:
    print(char)


# 使用 for 遍历字典。
for info in application_info:
    print(f'{info}: {application_info[info]}')


# 使用 iter() 创建列表迭代器。
iterator=iter(materials)


# 使用 next() 连续读取3个材料。
print(next(iterator))
print(next(iterator))
print(next(iterator))
# 解释为什么第四次读取会出现 StopIteration。

for index,material in enumerate(materials):
    print(index+1,material)