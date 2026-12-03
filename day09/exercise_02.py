materials = [
    "备案申请表.pdf",
    "营业执照.pdf",
    "备案申请表.pdf",
    "书面方案.pdf",
    "营业执照.pdf",
    "身份证.pdf",
    "书面方案.pdf"
]
# 将列表转换成集合。
n_file=set(materials)
print(n_file)

# 输出去重后的材料。
print(type(n_file))

# 输出去重后的材料数量。
print(len(n_file))

# 使用 add() 添加一份新材料。
n_file.add("新文件.pdf")
print(n_file)

# 使用 discard() 删除一份材料。
n_file.discard("备案申请表.pdf")
print(n_file)

# 验证添加重复材料不会增加数量。
print(len(n_file))
n_file.add("书面方案.pdf")
print(len(n_file))