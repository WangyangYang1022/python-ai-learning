def get_statusname(status:int)->str:
    dict_status={5:'不予受理',6:'予以通过',7:'补正'}
    return dict_status.get(status,"未知状态")

print("111")
def get_application_type(application_type: str) -> str:
    """
    获取申请类型
    """
    type_map = {
        "bab": "备案申请",
        "smfa": "书面方案",
        "bawj": "备案文件",
        "pzwj": "批准文件"
    }

    return type_map.get(application_type, "未知类型")