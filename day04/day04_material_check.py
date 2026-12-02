required_files = [
    "备案申请表",
    "书面方案",
    "审批文件"
]

uploaded_files = [
    "备案申请表",
    "书面方案"
]

missing_files = []

for file in required_files:
    if file not in uploaded_files:
        missing_files.append(file)

if len(missing_files) > 0:
    for file in missing_files:
        print("缺少的文件是:"+file)
else:
    print("不缺少文件")