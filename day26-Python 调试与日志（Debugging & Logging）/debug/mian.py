def calculate_total(materials):
    total = 0

    for material in materials:
        total += material["size"]

    return total


materials = [
    {"name": "申请表.pdf", "size": 10},
    {"name": "营业执照.pdf", "size": 20},
    {"name": "身份证.pdf", "size": 30},
]

result = calculate_total(materials)

print("材料总大小：", result)