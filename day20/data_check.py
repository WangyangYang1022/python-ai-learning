# 1. 编写申请编号校验
# 要求：
# - 申请编号不能为空。
# - 申请编号不能重复。
# - 申请编号必须是字符串。
def check_application_id(application_id,applications):
    if not application_id:
        return False,'申请编号不能为空'
    for application in applications:
        if application['application_id']==application_id:
            return False,'申请编号不能重复'
    return True, "申请编号校验通过"
# 2.编写申请金额校验
def check_amount(amount):
    try:
        amount=float(amount)
        if amount<=0:
            return False,'申请金额必须大于零'
        return True,amount
    except ValueError:
        return False,'申请金额必须是数字'
# 3. 编写申请状态校验
def check_status(status):
    try:
        status=int(status)
        if status not in[5,6,7]:
            return False, '申请状态必须在5、6、7之间'
        return True,status
    except ValueError:
        return False,'申请状态必须是数字'

#
# 4. 编写必需材料检查
# 今天规定以下三份材料为必需材料：
REQUIRED_MATERIALS = [
    "备案申请表.pdf",
    "营业执照.pdf",
    "书面方案.pdf"
]
def check_file(application):
    files=application.get('file',[])
    missing_file=[file for file in REQUIRED_MATERIALS if file not in files]
    if missing_file:
        return False,missing_file
    return True,'材料齐全'