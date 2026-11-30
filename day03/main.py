# 用信息清洗
application = {
    "id": "10001",
    "applicant": "  张三  ",
    "company": " 上海市 某某科技有限公司 ",
    "age": "28",
    "amount": "15000.50",
    "phone": "138-1234-5678",
    "type": "bab,smfa,bawj",
    "file_name": "备案申请.pdf"
}
application_id=int(application["id"])

applicant=application["applicant"].strip()
company=application["company"].strip().replace(" ","")
age=int(application["age"])
amount=float(application["amount"])
phone=application["phone"].replace("-","")
n_type=application["type"].split(",")
file_name=application["file_name"]

print(application_id)
print(applicant)
print(company)
print(age)
print(amount)

print(phone)
print(n_type)
print(file_name)

result=f"用户id:{application_id}\n,姓名：{applicant}\n,年龄：{age}\n,收入：{amount}\n,电话：{phone}"
print(result)

types=",".join(n_type)
print(types)

result2=(f"用户id:{application_id}\n"
         f"年龄：{age}\n")

print(result2)


code="31025199911210048"
phone="15648975689"

n_code=code[0:6]+"********"+code[13:]

print(n_code)

n_phone=phone[0:3]+"****"+phone[7:]

print(n_phone)