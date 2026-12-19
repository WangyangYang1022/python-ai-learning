from typing import Optional, Union

# 根据用户名 和年龄 返回字典用户信息
# def get_user_info(name: str, age: int) -> dict:
#     user_info = {'name': name, 'age': age}
#     return user_info
#
#
# def get_username() -> str:
#     return '张三'
#
#
# def add(a: int, b: int) -> int:
#     return a + b
#
#
# print(add('10', '24'))
#
#
# def none_return_test() -> None:
#     print('恭喜你执行成功')
#
#
# none_return_test()

# def get_materials() -> list[str]:
#     return ['a.pdf', 'b.pdf', 'c.pdf']
#
#
# print(get_materials())
#
#
# def get_status() -> list[int]:
#     return [5, 6, 7]
#
#
# print(get_status())
#
#
# def get_applications() -> list[dict[str, int | str]]:
#     return [{'name': '张三', 'age': 25}, {'name': '李四', 'age': 33}]
#
#
# print(get_applications())
#
#
# # 返回值 可以是str等 或者None
# def return_none_test() -> str | None:
#     return None
#
#
# def return_none_test_old_version() -> Optional[str]:
#     return None
#
#
# # 返回值可以使str 或者int float 等
# def return_union_demo() -> str | int | float:
#     return 'aaa'
#
#
# def return_union_demo2() -> Union[str, int]:
#     return 22
#
# def create_application(
#     applicant_name: str,
#     age: int,
#     amount: float,
#     is_approved: bool
# ) -> dict:
#     """根据用户名、年龄、薪资返回用户的基本情况"""
#     return {
#         "applicant_name": applicant_name,
#         "age": age,
#         "amount": amount,
#         "is_approved": is_approved
#     }
#
# application=create_application('zs',12,55.2,True)
# print(application)
# print(create_application.__doc__)
# help(create_application)
#
#
# class ApplicationService:
#     """
#     申请业务服务类。
#
#     负责申请信息的创建、查询和状态处理。
#     """
#
#     def get_application(self, application_id: str) -> dict:
#         """根据申请编号查询申请信息。"""
#         return {
#             "id": application_id
#         }
#
# print(ApplicationService.__doc__)
# print(ApplicationService.get_application.__doc__)


from application_service import (
    create_application,
    get_application_summary,
    calculate_total_amount,
    get_applications_by_status
)


def main() -> None:
    """程序入口。"""

    applications = []

    application1 = create_application(
        application_id="SQ001",
        applicant_name="张三",
        age=30,
        amount=1000.0,
        files=["营业执照", "备案申请表"]
    )

    application2 = create_application(
        application_id="SQ002",
        applicant_name="李四",
        age=35,
        amount=2000.0,
        files=["营业执照", "书面方案"]
    )

    applications.append(application1)
    applications.append(application2)

    for application in applications:
        summary = get_application_summary(application)
        print(summary)

    total_amount = calculate_total_amount(applications)

    print("申请总金额：", total_amount)
    print("申请总数量：", len(applications))


if __name__ == "__main__":
    # main()

    applications = [
        {
            "id": "SQ001",
            "applicant_name": "张三",
            "age": 30,
            "amount": 1000.0,
            "files": ["营业执照"],
            "status": 1
        },
        {
            "id": "SQ002",
            "applicant_name": "李四",
            "age": 35,
            "amount": 2000.0,
            "files": ["备案申请表"],
            "status": 6
        }
    ]

    results=get_applications_by_status(applications,1)
    print(results)
