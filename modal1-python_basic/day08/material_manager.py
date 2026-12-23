# ==================================
# 1. 初始化申请材料
# ==================================
# 初始化材料清单。
materials = [
    "备案申请表.pdf",
    "营业执照.pdf",
    "身份证.pdf"
]

# ==================================
# 2. 新增材料
# ==================================

def add_file(file):
    if file not in materials:
        materials.append(file)
    else:
        print("文件已存在，请勿重复添加")



# 删除指定材料。
def remove_file(file):
    if file in materials:
        materials.remove(file)
    else:
        print("文件不存在，无需删除")

# 修改材料名称。
def change_file(filename):
    if filename in materials:
        f_index=materials.index(filename)
        materials[f_index]=filename
    else:
        print("无找到目标文件，无法修改，请重新确认")


# 查询指定材料是否存在。
def find_file(filename):
    if filename in materials:
        return True
    else:
        return False



# 检查必需材料是否齐全。
# 必需材料
required_materials = [
    "备案申请表.pdf",
    "营业执照.pdf",
    "身份证.pdf",
    "书面方案.pdf"
]
def check_file(filename):
    flag=True
    for material in required_materials:
        if material in materials:
            continue
        else:
            return False
    return flag

# 统计材料数量。
def count_files():
    return len(materials)

#
# 输出最终材料清单。
def list_files():
    for index in range(len(materials)):
        print(f"第{index+1}个文件，名字是：{materials[index]}")
if __name__ == "__main__":
    print("#"*10+"初始化文件清单")
    list_files()

    add_file("身份证.pdf")

    print("#" * 10 + "添加身份证pdf后")
    list_files()


    remove_file("备案申请表")
    print("#" * 10 + "删除备案申请表后")
    list_files()









