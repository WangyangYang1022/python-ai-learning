# 1. 申请基本信息
application = {
    "application_id": "JKX20261204001",
    "applicant_name": "张三",
    "district": "长宁区",
    "status": 7
}

# 2. 申请材料列表
materials = [
    "备案申请表.pdf",
    "营业执照.pdf",
    "书面方案.pdf",
    "审批文件.pdf",
    "交通审批材料.pdf",
    "电力审批材料.pdf",
    "信息部门审批材料.pdf",
    "申请人身份证明.pdf",
    "现场照片.pdf",
    "其他补充材料.pdf"
]

# 3. 材料上传状态
statuses = [
    "已上传",
    "已上传",
    "已上传",
    "已上传",
    "未上传",
    "已上传",
    "未上传",
    "已上传",
    "已上传",
    "未上传"
]

# 每页展示3份材料。
#
#
#
# 支持指定页码查看材料。
#
#
#
# 显示材料序号。
for index,material in enumerate(materials,start=1):
    print(f'{index}:{material}')
#
#
#
# 显示材料上传状态。
for ma,sta in zip(materials,statuses):
    print(f'{ma}:{sta}')
#
#
#
# 显示当前页码和总页数。
#
#
#
# 获取申请编号和申请人姓名。
ids,name=application["application_id"],application["applicant_name"]
print(ids,name)

#
#
#
# 显示最后两份材料。
print(materials[-2:])

page_size = 3
page_number = 2

# 计算总页数
total_count = len(materials)
total_pages = (total_count + page_size - 1) // page_size

# 检查页码
if page_number < 1 or page_number > total_pages:
    print("页码不合法")
else:
    # 计算切片起始位置和结束位置
    start = (page_number - 1) * page_size
    end = start + page_size

    # 使用切片获取当前页材料
    current_materials = materials[start:end]
    current_statuses = statuses[start:end]

    print("\n当前页：", page_number, "/", total_pages)
    print("-" * 50)

    # 使用 zip 和 enumerate
    for index, (material, material_status) in enumerate(
        zip(current_materials, current_statuses),
        start=start + 1
    ):
        print(
            f"第{index}项：{material} "
            f"状态：{material_status}"
        )

