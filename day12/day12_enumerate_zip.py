materials = [
    "备案申请表.pdf",
    "营业执照.pdf",
    "书面方案.pdf",
    "审批文件.pdf",
    "交通审批材料.pdf"
]

statuses = [
    "已上传",
    "已上传",
    "未上传",
    "已上传"
]

# 使用 enumerate() 从1开始显示材料序号。
for index,ma in enumerate(materials,start=1):
    print(index,ma)


# 使用 zip() 同时输出材料名称和上传状态。

for ma,status in zip(materials,statuses):
    print(ma,status)
# 使用 zip() 将材料名称和状态转换为字典。
ma_sta_dic=dict(zip(materials,statuses))
print(ma_sta_dic)
#
#
un_upload_file=[]

# 统计未上传的材料。
for key,value in ma_sta_dic.items():
    if value=='未上传':
        un_upload_file.append(key)
print(un_upload_file)

#
#
#
# 故意删除一个状态，观察 zip() 的输出变化，并解释原因。
# zip(materials,statuses)
for ma,status in zip(materials,statuses):
    print(ma,status)