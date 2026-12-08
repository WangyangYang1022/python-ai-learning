
# =========================
# 申请数据
# =========================

applications = [
    {
        "id": "SQ001",
        "name": "张三",
        "age": 30,
        "status": 6,
        "amounts": [1000, 2000, 3000],
        "materials": [
            "申请表.pdf",
            "营业执照.pdf",
            "书面方案.pdf"
        ]
    },
    {
        "id": "SQ002",
        "name": "李四",
        "age": 16,
        "status": 7,
        "amounts": [500, 800],
        "materials": [
            "申请表.pdf",
            "书面方案.pdf"
        ]
    },
    {
        "id": "SQ003",
        "name": "王五",
        "age": 45,
        "status": 5,
        "amounts": [1200, 1800],
        "materials": [
            "申请表.pdf",
            "营业执照.pdf"
        ]
    }
]


# =========================
# 函数一：获取申请状态
# =========================

def get_status_name(status: int) -> str:
    status_map = {
        5: "不予受理",
        6: "准予批准",
        7: "补正"
    }

    return status_map.get(status, "未知状态")


# =========================
# 函数二：校验申请记录
# =========================

def validate_application(application: dict) -> bool:

    if not application.get("id"):
        return False

    if application.get("age", 0) < 18:
        return False

    materials = application.get("materials", [])

    if "申请表.pdf" not in materials:
        return False

    if "营业执照.pdf" not in materials:
        return False

    return True


# =========================
# 函数三：计算费用
# =========================

def calculate_total_amount(amounts: list[float]) -> float:
    return sum(amounts)


# =========================
# 函数四：打印申请详情
# =========================

def print_application(application: dict):

    print("==============================")
    print("申请编号：", application["id"])
    print("申请人：", application["name"])
    print("年龄：", application["age"])

    status_name = get_status_name(
        application["status"]
    )

    print("申请状态：", status_name)

    total = calculate_total_amount(
        application["amounts"]
    )

    print("费用总额：", total)

    print("申请材料：")

    for material in application["materials"]:
        print("-", material)

    print("==============================")


# =========================
# 主程序
# =========================

def main():

    for application in applications:

        print_application(application)

        if validate_application(application):
            print("审核结果：符合基本申请要求")
        else:
            print("审核结果：不符合基本申请要求")

        print()


if __name__ == "__main__":
    main()
