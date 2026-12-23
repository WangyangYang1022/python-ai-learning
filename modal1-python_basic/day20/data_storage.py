import json
from pathlib import Path

BASE_Path=Path('__file__').resolve().parent
DATA_Path=BASE_Path / 'data_day20'

DATA_Path.mkdir(parents=True,exist_ok=True)

JSON_File=DATA_Path / 'application.json'

JSON_File.touch(exist_ok=True)

def load_applications():
    try:
        with JSON_File.open('r',encoding='utf-8')as file:
            applications=json.load(file)
            if not isinstance(applications,list):
                raise ValueError("申请数据格式错误，根节点必须是列表")
        return applications
    except json.JSONDecodeError:
        raise ValueError("JSON 文件格式错误，请检查数据文件")

    except OSError as exc:
        raise RuntimeError(f"读取申请数据失败：{exc}")


def save_applications(applications):
    try:
        with JSON_File.open('w',encoding='utf-8') as file:
            json.dump(applications,file,ensure_ascii=False,indent=4)
    except OSError:
        raise '数据保存文件失败'

