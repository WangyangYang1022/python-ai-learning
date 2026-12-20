from fastapi import FastAPI

app = FastAPI(title='FastApi测试', version='1.0.1', description='这是一个FastApi测试项目')


@app.get('/hello')
def hello_demo():
    return 'Hello FastAPI'


@app.get('/get_application')
def get_application():
    application = {'name': '张三', 'age': 25, 'amount': 15.2, 'files': ['申请材料.pdf', '法人身份证.pdf']}
    return application

applications = [
    {
        "application_id": "A001",
        "applicant_name": "张三",
        "status": 6
    },
    {
        "application_id": "A002",
        "applicant_name": "李四",
        "status": 7
    },
    {
        "application_id": "A003",
        "applicant_name": "王五",
        "status": 5
    }
]

@app.get("/applications")
def get_applications():
    return {
        "code": 200,
        "message": "查询成功",
        "data": applications
    }