year="2026"

city=" 上海市 "

strs="bab,smfa,bawj"

phone="15263568979"

money=12345.678

filename="申请材料.PDF"

print(int(year)+1)

print(city.strip())

print(strs.split(","))

print(phone[0:3]+"****"+phone[7:])

print(f"{money:.2f}")

print(filename.lower().endswith(".pdf"))