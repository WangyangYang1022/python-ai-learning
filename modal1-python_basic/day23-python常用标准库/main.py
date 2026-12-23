# 1. 根据申请日期创建目录。
# 2. 为每条申请生成唯一编号。
# 3. 按照申请编号创建独立目录。
# 4. 统计所有申请的审批状态。
# 5. 统计各个区县的申请数量。
# 6. 输出 Python 运行环境信息。
# 7. 支持命令行传递日期和存储目录
from pathlib import Path

from datetime import datetime

from uuid import uuid4

from collections import Counter,defaultdict

import argparse
# 模拟申请数据
applications = [
    {"name": "张三", "district": "长宁区", "status": 6},
    {"name": "李四", "district": "浦东新区", "status": 7},
    {"name": "王五", "district": "长宁区", "status": 6},
    {"name": "赵六", "district": "静安区", "status": 5},
    {"name": "钱七", "district": "长宁区", "status": 7},
    {"name": "孙八", "district": "浦东新区", "status": 6},
]
current_path=Path('__file__').resolve().parent
create_fold=datetime.now().strftime('%Y-%m-%d')
all_path=current_path / 'uploads' / create_fold

def create_current_date_dir():
    Path.mkdir(all_path, parents=True, exist_ok=True)

def get_uuid():
    return str(uuid4())
def add_uuid():
    for index,application in enumerate(applications,start=1):
        application['uuid']=get_uuid()+'-'+str(index)

def create_uuid_fold():
    for application in applications:
        Path.mkdir(all_path / application.get('uuid'),parents=True,exist_ok=True)

def status_district():
    dict_status = {}
    dict_district = {}
    status = defaultdict(int)
    district = defaultdict(int)
    for application in applications:
        status[application.get('status')] += 1
        district[application.get('district')] += 1

    print(dict(status))
    print(dict(district))

def argparse_demo():
    parser=argparse.ArgumentParser(description='这是一个测试案例')
    parser.add_argument('--name',type=str,default='张三')
    parser.add_argument('--age',type=int,default=22)
    args=parser.parse_args()

    return args


if __name__=='__main__':

    # # 1.根据申请日期创建目录
    create_current_date_dir()
    # # 2.为每条申请生成唯一编号
    # add_uuid()
    # print(applications)
    # # 3.按照申请编号创建独立目录
    # create_uuid_fold()

    # 4. 统计所有申请的审批状态。
    # 5. 统计各个区县的申请数量。
    status_district()
    # 支持命令行传递日期和存储目录
    args=argparse_demo()
    print(args.name)
    print(args.age)






