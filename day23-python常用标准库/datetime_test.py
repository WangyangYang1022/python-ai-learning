from datetime import date, datetime, timedelta

data_now=datetime.now()
str_time=data_now.strftime('%Y-%m-%d %H:%M:%S')
# datetime转换字符串
print(str_time)
print(type(str_time))


p_time=datetime.strptime(str_time,'%Y-%m-%d %H:%M:%S')
# 字符串转换datetime
print(p_time)
print(type(str_time))

# 两个datetime 可以直接相减 计算两个日期相差天数
app_date=datetime(2026,10,25)
check_date=datetime(2026,12,18)
date_number=check_date-app_date
print(date_number.days)

# 可以计算datetime日期的前后几天的日期
five_date=datetime.now()+timedelta(5)
print(five_date)

before_five_date=data_now-timedelta(2)
print((before_five_date.toordinal() + 6) % 7)
