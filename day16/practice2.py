# 申请编号	必填
# 申请人姓名	必填
# 申请金额	必填，必须是大于0的数字
# 申请状态	5、6、7
# 申请材料	必须是列表
# 审核意见	可以为空
from email.mime import application


# 1. 姓名为空时，提示错误。
# 2. 申请编号为空时，提示错误。
# 3. 金额不是数字时，提示错误。
# 4. 金额小于等于0时，提示错误。
# 5. 状态不属于 5、6、7 时，提示错误。
# 6. 字典缺少必填字段时，提示缺失字段。
# 7. 所有异常都必须得到合理处理，不能直接崩溃。

class ApplicationExcept(Exception):
    pass

def main_test(application):
    application_zd=['id','name','amount','status','materials']
    for app in application_zd:
        if app not in application:
            raise KeyError(f'缺少必要字段:{app}')

    if not application['id'].strip():
        raise ApplicationExcept('申请编号不能为空')
    if not application['name'].strip():
        raise ApplicationExcept('申请姓名不能为空')

    try:
        amount=float(application['amount'])
    except (KeyError,TypeError) as exc:
        raise ApplicationExcept("申请金额必须是数字")

    if amount<0:
        raise ApplicationExcept("申请金额必须大于零")

    if application['status'] not in (5,6,7):
        raise ApplicationExcept('申请状态必须是5、6、7')

    if not isinstance(application['materials'],list):
        raise ApplicationExcept("申请材料必须是集合")

    return True


def main():
    application={
        "id": "A001",
        "name": "张三",
        "amount": "12800.50",
        "status": 7,
        "materials": [
            "申请表.pdf",
            "营业执照.pdf"
        ],
        "review_opinion": "请补充相关材料"
    }
    try:
        main_test(application)
    except KeyError as exc:
        print("数据字段错误：", exc)

    except ApplicationExcept as exc:
        print("申请校验失败：", exc)

    else:
        print("申请信息校验通过")
        print("申请编号：", application["id"])
        print("申请人：", application["name"])
        print("申请金额：", application["amount"])
        print("申请状态：", application["status"])
        print("申请材料：", application["materials"])

    finally:
        print("申请信息处理结束")


if __name__=='__main__':
    main()