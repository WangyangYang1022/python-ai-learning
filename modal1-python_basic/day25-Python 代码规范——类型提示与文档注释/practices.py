# 为以下函数添加完整类型提示：
# - 参数类型明确。
# - 返回值类型明确。
# - 考虑可能查询不到申请的情况。

def get_application_status(application_id: str) -> str | None:
    # 逻辑实现
    return None


def update_application_status(application_id: str, status: int) -> bool:
    # 逻辑实现
    return True


def get_applications_by_status(applications: list[dict[str, str | int | float]], status: int) -> list[dict[
    str, str | int | float]] | list:
    return []
