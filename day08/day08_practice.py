materials = [
    "申请表.pdf",
    "营业执照.pdf",
    "身份证.pdf"
]
print("初始化\n" + ",".join(materials))
# 添加 书面方案.pdf。
materials.append("书面方案.pdf")
print("添加 书面方案.pdf " + ",".join(materials))

# 添加 承诺书.pdf。
materials.append("承诺书.pdf")
print("添加 承诺书.pdf " + ",".join(materials))

# 删除 身份证.pdf。
if "身份证.pdf" in materials:
    materials.remove("身份证.pdf")
else:
    print("身份证.pdf附件不存在，无需删除")

print("删除 身份证.pdf " + ",".join(materials))

# 将 申请表.pdf 修改为 备案申请表.pdf。
if "申请表.pdf" in materials:
    f_index = materials.index("申请表.pdf")
    materials[f_index] = "备案申请表.pdf"
print("将 申请表.pdf 修改为 备案申请表.pdf" + ",".join(materials))

# 判断 营业执照.pdf 是否存在。
if "营业执照.pdf" in materials:
    print("营业执照.pdf存在")
else:
    print("营业执照.pdf不存在")

print("判断 营业执照.pdf 是否存在" + ",".join(materials))

# 输出材料数量。
print(len(materials))

# 输出全部材料。
for index in range(len(materials)):
    print(f"第{index + 1}个文件，{materials[index]}")
