from fastapi import FastAPI
from base_modal import ApplicationModal

post_app=FastAPI(title="title",description="描述",version="1.1.1")
applications= []
@post_app.post("/test")
def post_demo(application:ApplicationModal):
    new_application=application.model_dump()
    applications.append(new_application)
    return {
        "code": 200,
        "message": "创建成功",
        "data": new_application
    }

