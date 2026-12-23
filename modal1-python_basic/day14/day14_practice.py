# def create_applicate(name,age,city):
#     application={'name':name,'age':age,'city':city}
#     return application
#
#
# applicate=create_applicate("张三",33,"上海")
# print(applicate)
#
# applicate2=create_applicate(city='sh',age=25,name='ls')
# print(applicate2)
#
# applicate3=create_applicate('ls',city='pd',age=25)
# print(applicate3)
#
# def new_applicate(name,status=6):
#     application={'name':name,'status':status}
#     return application
#
# applicate11=new_applicate("zs")
# print(applicate11)
# applicate12=new_applicate("zs",status=5)
# print(applicate12)

def create_applicate(name,status=6,quname='浦东新区'):
    applicate={'name':name,'status':status,'quname':quname}
    return applicate

applicate=create_applicate('zs')
applicate2=create_applicate('ls',5)
applicate3=create_applicate('ww',6,'长宁区')

print(applicate)
print(applicate2)
print(applicate3)