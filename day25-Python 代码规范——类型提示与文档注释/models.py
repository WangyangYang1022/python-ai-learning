from typing import TypedDict
class Application(TypedDict):
    """
    创建一个申请用户基本信息的类
    """
    id: str
    applicant_name: str
    age: int
    amount: float | int
    status: int
    files: list[str]
