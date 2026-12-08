# 1. 申请人必须传入。
# 2. 审核人默认为系统管理员。
# 3. 审核状态默认为 0。
# 4. 审核意见默认为待审核。
# 5. 分别使用默认值和自定义值调用函数。

def create_user(name,checked='系统管理员',status=0,check_content='待审核'):
    user={'name':name,'checked':checked,'status':status,'check_content':check_content}
    return user

user=create_user('zs')
user2=create_user('ls','经办人',5,'审核通过')
print(user)
print(user2)
