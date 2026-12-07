application = (
    "A001",
    "李四",
    "长宁区",
    6
)

materials = [
    "申请表.pdf",
    "营业执照.pdf",
    "书面方案.pdf",
    "审批文件.pdf",
    "交通审批材料.pdf",
    "电力审批材料.pdf",
    "现场照片.pdf",
    "身份证明.pdf"
]

statuses = [
    "已上传",
    "已上传",
    "未上传",
    "已上传",
    "未上传",
    "已上传",
    "已上传",
    "未上传"
]

# 解包申请编号、姓名、区域、状态	解包
# 2	获取前3份材料	切片
# 3	获取最后2份材料	负数切片
# 4	每页展示2份材料	切片分页
# 5	从1开始输出材料序号	enumerate
# 6	将材料名称与上传状态对应	zip
# 7	统计未上传材料	zip + 循环
# 8	获取全部材料的倒序列表	反向切片
# 9	创建材料名称与状态的字典
#
# codes,name,quname,status=application
# print(codes,name,quname,status)
#
# print(materials[:3])
#
# print(materials[-2:])
#
# for index,material in enumerate(materials,start=1):
#     print(index,material)
#
# ma_st_list=dict(zip(materials,statuses))
# print(ma_st_list)
#
# for key,value in zip(materials,statuses):
#     if value=='未上传':
#         print(f'{key}文件未上传')
#
#
# print(materials)
# print(materials[::-1])
#
# print(ma_st_list)
# 每页展示2份材料	切片分页
print(materials)
page_size=2
# 计算总页数
total_count = len(materials)
total_pages = (total_count + page_size - 1) // page_size

print(total_count,total_pages)
current_page=1
while current_page<=total_pages:
    print(f"当前第{current_page}页")
    start=current_page*page_size-page_size
    end=start+page_size
    print(materials[start:end])
    current_page+=1


a = [1, 2, 3]
b = ["A", "B"]
print(dict(zip(a,b)))
print(list(zip(a, b)))