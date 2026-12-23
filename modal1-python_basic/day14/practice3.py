# 1. 申请编号为必填参数。
# 2. 可以传入任意数量的文件。
# 3. 输出申请编号。
# 4. 输出所有上传文件。
# 5. 统计文件数量。
# def upload_userinfo(ids,name,*files):
#     print(f'申请编号是：{ids}')
#     for file in files:
#         print(file)
#     print(f'文件数量为：{len(files)}')
#
# upload_userinfo("SJ202511111",'zs','a.pdf','b.pdf','c.pdf','e.pdf')

def create_user(**args):
    user={}
    for key,value in args.items():
        user[key]=value
        print(f'{key}:{value}')

    return user


user=create_user(name='sz',email='12@qq.com',mobile='123123123',password='Password@123',age=20,sex='female')
print(user)

