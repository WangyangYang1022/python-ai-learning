def create_application(applicant_name,status=0,*materials,**extra):
    application={'applicant_name':applicant_name,'status':status,'materials':list(materials),'extra':extra}
    return application






# {
#     "applicant_name": "张三",
#     "status": 0,
#     "materials": [
#         "上海市城市道路架设临时架空线备案表.pdf",
#         "书面方案.pdf",
#         "营业执照.pdf"
#     ],
#     "extra": {
#         "phone": "13800000000",
#         "district": "长宁区",
#         "company": "上海某某科技有限公司"
#     }
# }
application = create_application(
    "张三",
    0,
    "上海市城市道路架设临时架空线备案表.pdf",
    "书面方案.pdf",
    "营业执照.pdf",
    phone="13800000000",
    district="长宁区",
    company="上海某某科技有限公司"
)
print(application)
