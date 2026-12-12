import json
from pathlib import Path
BASE_PATH=Path(__file__).parent
DATA_PATH=BASE_PATH / 'data'
APPLICATION_PATH=DATA_PATH / 'application.txt'

applications = [
    {
        "application_id": "A001",
        "applicant_name": "张三",
        "age": 30,
        "status": 6,
        "materials": ["申请表.pdf", "营业执照.pdf"],
        "approved": True
    },
    {
        "application_id": "A002",
        "applicant_name": "李四",
        "age": 28,
        "status": 7,
        "materials": ["申请表.pdf"],
        "approved": False
    },
    {
        "application_id": "A003",
        "applicant_name": "王五",
        "age": 35,
        "status": 5,
        "materials": ["申请表.pdf", "书面方案.pdf"],
        "approved": False
    },
    {
        "application_id": "A004",
        "applicant_name": "赵六",
        "age": 40,
        "status": 7,
        "materials": ["申请表.pdf", "营业执照.pdf"],
        "approved": False
    },
    {
        "application_id": "A005",
        "applicant_name": "钱七",
        "age": 26,
        "status": 6,
        "materials": ["申请表.pdf", "承诺书.pdf"],
        "approved": True
    }
]
def save_application(data):
    DATA_PATH.mkdir(exist_ok=True)
    with APPLICATION_PATH.open('w',encoding='utf-8') as file:
        json.dump(applications,file,ensure_ascii=False,indent=2)
    print("保存成功")

def read_application(path):
    try:
        with APPLICATION_PATH.open('r',encoding='utf-8') as file:
            read=json.load(file)
            return read
    except FileNotFoundError as exc:
        print("文件不存在")
        return []
    except OSError:
        print("文件读取失败")
        return []

