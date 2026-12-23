materials = [
    "备案申请表.pdf",
    "身份证.pdf",
    "营业执照.pdf"
]

# 使用 append 添加 书面方案.pdf。
materials.append("书面方案.pdf")

print(materials)
#
#
#
# 使用 extend 添加 承诺书.pdf 和 授权委托书.pdf。
n_materials=["承诺书.pdf","授权委托书.pdf"]
materials.extend(n_materials)

print(materials)
#
#
#
# 使用 insert 在第一个位置添加 材料目录.pdf。
materials.insert(0,"材料目录.pdf")
print(materials)
#
#
#
# 使用 remove 删除 身份证.pdf。
if "身份证.pdf" in materials:
    materials.remove("身份证.pdf")
else:
    print("无当前材料，无法删除，请重新确认")
print(materials)
#
#
#
# 使用 pop 删除最后一份材料。
d_materials=materials.pop()
print(materials)
len_value=len(materials)

d_materials2=materials.pop(len_value-1)
print(materials)
#
#
#
# 输出被删除的材料。
print(d_materials,d_materials2,sep="---")
#
#
#
# 输出最终材料清单

print(materials)