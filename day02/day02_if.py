age = 33
if age > 18:
    print("成年了")
else:
    print("未成年")


scords = 90;
if scords >= 90:
    print("优秀")
elif scords >= 80:
    print("良好")
elif scords >= 60:
    print("及格")
else:
    print("不及格")

account="admin"
password="Password@123"
is_enabled=True

if account=="admin":
    if password=="Password@123":
        if is_enabled:
            print("登陆成功")
        else:
            print("账户已禁用")
    else:
        print("密码有误")

else:
    print("用户名有误")
