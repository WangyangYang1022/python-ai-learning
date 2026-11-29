# status=int(input("请输入状态"))
# if status ==5:
#  print("不予受理")
# elif status ==6:
#  print("予以通过")
# elif status ==7:
#  print("补正")
# else:
#  print("请输入正确的状态信息")

has_application = False
has_books = False
has_checked = False
if has_application and has_books and has_checked:
    print("材料完成，回家等通知")
else:
    print("材料不够，赶紧回家吧")

miss_file = []
if not has_application:
    miss_file.append("申请材料缺")

if not has_books:
    miss_file.append("书面材料")

if not has_checked:
    miss_file.append("核定材料")

if has_application and has_books and has_checked:
    print("材料完成，回家等通知")
else:
    if len(miss_file) > 0:
        print("材料不够，缺少的材料有：")
        for m_file in miss_file:
            print(m_file)
    else:
        print("材料不够，赶紧回家吧")


all_day=10
com_day=4

rem_day=all_day - com_day

if rem_day>5:
    print("正常办理")
elif rem_day>0:
    print("即将超期")
elif rem_day==0:
    print("今日超期，请尽快办理")
else:
    print("已超期")
