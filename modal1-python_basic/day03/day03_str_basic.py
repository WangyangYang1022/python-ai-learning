name='zs'
company="上海XX信息技术有限公司"

# description="""这是一家上市的 技术 开发 公司
# 主要是做
# 软件开发"""
#
# print(name)
#
# print(company)
#
# print(description)
#
# print(len(name))
# print(len(company))
#
# languages="Python"
#
# print(languages[0])
# print(languages[1])
#
# for language in languages:
#     print(language)

# 字符串 切片

# text="Python Ai Languages"
#
# print(text[0:6])
# print(text[0:8])
#
# print(text[1:3])
#
# print(text[:6])
#
# print(text[0:])
#
# print(text[::-1])

# 字符串修改

# name="Python"

# 报错
# name[0]="A"
# print(name)

# name="A"+name[1:]
#
# print(name)

# 去除收尾空行

# name="AAAAzsAAAA"
#
# print(name)

# name=name.strip()
#
# print(name)

# print(name.lstrip())
# print(name.rstrip())

# print(name.strip("A"))
#
# text="   张珊   "
#
# print(text.strip(" "))

# phone="152-2015-1569"
#
# print(phone.replace("-",""))
#
# company="  上海 菜蔬信息 技术 有限 公司 "
# company=company.strip()
# print("调用strip函数之后:"+company)
# print(company.replace(" ",""))
# print(company.strip())

# split 函数 调用

# likes="java,C,C#,C++,python,go"
#
# likes=likes.split(",")
# print(likes)

# join函数
# types=["a","b","c"]
#
# n_type=",".join(types)
#
# print(n_type)

# find  in 函数

# text="my development language is python"
#
#
# print(text.find("is"))
#
# print(text.find("Java"))
#
# print("python" in text)
# print("Java" in text)

# startwith endwith

filename="身份证.pdf"
print(filename.startswith("身份证"))
print(filename.endswith(".PDF"))
print(filename.upper().endswith(".PDF"))




