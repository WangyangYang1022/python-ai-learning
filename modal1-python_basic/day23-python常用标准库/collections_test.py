from collections import Counter, defaultdict
from uuid import uuid4
import random

from datetime import datetime

statuses = [
    6, 7, 6, 5, 7,
    6, 6, 5, 7, 6
]

# statuses_dict={}
# for status in statuses:
#     if status not in statuses_dict:
#         statuses_dict[status]=0
#     statuses_dict[status]+=1
#
# print(statuses_dict)
#
# counter_dict=Counter(statuses)
# print(counter_dict.most_common(1))

# defaultdict：默认字典

# dict_default={}
# dict_default['name']='zs'
# print(dict_default)

# demo=defaultdict(int)
#
# demo['张三']+=1
# demo['李四']+=1
# print(dict(demo))
#
#
# applications = [
#     {"district": "长宁区", "status": 6},
#     {"district": "浦东新区", "status": 7},
#     {"district": "长宁区", "status": 6},
#     {"district": "长宁区", "status": 5}
# ]
#
# district_dict=defaultdict(int)
# for application in applications:
#     district_dict[application.get('district')]+=1
#
# print(dict(district_dict))


# 提供 20 条模拟申请数据，完成：
# 1. 统计各种审批状态的数量。
# 2. 找出出现次数最多的审批状态。
# 3. 统计各区县申请数量。
# 4. 输出申请数量最多的区县。
# print(range().index())
district = [
    '黄浦区', '徐汇区', '长宁区', '静安区', "普陀区", "虹口区", "杨浦区", "闵行区", "宝山区", "嘉定区", "浦东新区",
    "金山区", "松江区", "青浦区", "奉贤区", "崇明区"]
status = [5, 6, 7]
applications = []
for a in range(1, 21):
    application = {'id': str(uuid4()), 'district': random.choice(district), 'status': random.choice(status),
                   'application_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
    applications.append(application)

status_defaultdict=defaultdict(int)
district_defaultdict=defaultdict(int)

for application in applications:
    status_defaultdict[application.get('status')]+=1
    district_defaultdict[application.get('district')]+=1

print(status_defaultdict)
print(district_defaultdict)

top_status=dict(status_defaultdict)
top_district=dict(district_defaultdict)

print(Counter(top_status))
print(Counter(top_district))
print(Counter(top_status).most_common(1))
print(Counter(top_district).most_common(1))



