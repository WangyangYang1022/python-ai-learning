# int_value=0
# try:
#     int_value=int('abc')
# except ValueError:
#     print('字符串转换异常')
# else:
#     print(int_value)
#
# finally:
#     # print('我都会执行')
# demo_value=0
# try:
#     demo_value=float(input("请输入要抓换的数据："))
# except (ValueError,TypeError) as exc:
#     print('转换失败',exc)
#
# else:
#     print(demo_value)
# finally:
#     print('我执行到了')

# application={'name':'zs'}
#
# age=''
# try:
#     age=application['age']
#
# except (KeyError,TypeError) as exc:
#     print('获取失败',exc)
#
# else:
#     print(age)
# finally:
#     print('我执行了')

# isinstance('55',float)
#
# print(not isinstance('qq',float))

# def amount_test(amount):
#     if not isinstance(amount,float):
#         raise TypeError('不是float数据')
#
#     if amount<=0:
#         raise ValueError('数据不能小于零')
#
#     if amount>50000:
#
#         raise ValueError("数据过大")
#
#     return True
#
#
# try:
#     amount_test('ss')
# except (ValueError,TypeError) as exc:
#     print(exc)


class ApplicationExcept(Exception):
    pass

class InvalidExcept(ApplicationExcept):
    pass


def amount_test(amount):
    if amount<0:
        raise InvalidExcept("数据异常")
    return True

try:
    amount_test(-20)
except InvalidExcept as exc:
    print(exc)




