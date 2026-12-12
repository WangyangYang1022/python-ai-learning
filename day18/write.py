# with open('application.txt','a',encoding='utf-8') as file:
#     file.write("name:'张三'\n")
#     file.write("age:15'\n")
#     file.write("status:5\n")

with open('application.txt','w',encoding='utf-8') as file:
    content=file.write("我的天啊")
    content2=file.write('123456')

print(content)
print(content2)
