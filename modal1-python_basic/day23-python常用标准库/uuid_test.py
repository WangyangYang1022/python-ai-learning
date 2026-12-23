from uuid import uuid4
from datetime import datetime


def create_application():
    application = {'id': str(uuid4()), 'name': '张三', 'age': 25,
                   'application_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
    return application


result=create_application()
print(result)

for a in range(1,101):
    print(f'第{a}个UUID:{str(uuid4())}')


break_point=1
while break_point<101:
    print(f'while循环------第{break_point}个UUID:{str(uuid4())}')
    break_point+=1
