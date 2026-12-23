# 申请人必须满足：
# 1. 年龄在 18～60 岁之间。 2. 企业营业执照已经上传。 3. 备案申请表已经上传。 4. 申请状态不能是已提交。

applicant = {
    "name": "张三",
    "age": 30,
    "has_license": True,
    "files": [
        "备案申请表",
        "书面方案"
    ],
    "status": "待提交"
}

required_files = [
    "备案申请表",
    "书面方案"
]

age = applicant["age"]
has_license = applicant["has_license"]
files = applicant["files"]
status = applicant["status"]

check_age = 18 < age < 60

missing_files = []

for file in required_files:
    if file not in files:
        missing_files.append(file)

if check_age and has_license and len(missing_files) == 0 and status != "已提交":
    print("符合申请条件")
else:
    print("不符合申请条件")
