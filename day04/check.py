required_files = [
    "备案申请表",
    "书面方案",
    "审批文件",
    "企业营业执照"
]

uploaded_files = [
    "备案申请表",
    "书面方案",
    "企业营业执照"
]

# 找出缺失材料，并输出缺失材料数量。

other_files = []

for file in required_files:
    if file not in uploaded_files:
        other_files.append(file)

for file in other_files:
    print(f"确实的材料是：{file}")

print(f"缺少的材料个数为：{len(other_files)}")