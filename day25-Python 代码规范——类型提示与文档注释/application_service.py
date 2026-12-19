from unittest import result

from models import Application
from validators import validate_application


def create_application(
    application_id: str,
    applicant_name: str,
    age: int,
    amount: float,
    files: list[str]
) -> Application:
    """
    创建政务审批申请。

    Args:
        application_id: 申请编号。
        applicant_name: 申请人姓名。
        age: 申请人年龄。
        amount: 申请金额。
        files: 申请材料。

    Returns:
        创建成功的申请信息。

    Raises:
        ValueError: 申请信息不符合要求时抛出。
    """

    application: Application = {
        "id": application_id,
        "applicant_name": applicant_name,
        "age": age,
        "amount": amount,
        "files": files,
        "status": 1
    }

    if amount < 0:
        raise ValueError("申请金额不能小于0")

    if not validate_application(application):
        raise ValueError("申请信息校验失败")

    return application


def get_application_summary(
    application: Application
) -> dict[str, str | int | float]:
    """
    获取申请摘要。

    Args:
        application: 申请信息。

    Returns:
        包含申请编号、申请人、状态和金额的摘要。
    """

    return {
        "id": application["id"],
        "applicant_name": application["applicant_name"],
        "status": application["status"],
        "amount": application["amount"]
    }


def calculate_total_amount(
    applications: list[Application]
) -> float:
    """
    统计所有申请的金额。

    Args:
        applications: 申请记录列表。

    Returns:
        申请金额总和。
    """

    return sum(
        application["amount"]
        for application in applications
    )


def get_applications_by_status(
    applications: list[Application],
    status: int
) -> list[Application]:
    """
    根据申请状态筛选申请记录。
    """
    results=filter(lambda item:item['status']==status,applications)
    return list(results)