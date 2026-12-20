def get_status_name(status: int) -> str:
    status_map = {
        5: "不予受理",
        6: "准予批准",
        7: "补正",
    }

    return status_map.get(status, "未知状态")

def calculate_fee(amount: float, rate: float = 0.0) -> float:
    if amount < 0:
        raise ValueError("金额不能小于0")

    if rate < 0:
        raise ValueError("费率不能小于0")

    return amount * rate