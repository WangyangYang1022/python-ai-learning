applicant_user="张三"
company_name="上海XX科技有限公司"
apply_type="市民一件事办理"
apply_status="待提交"

apply_id="SQ202611290001"
print("==========申请信息============")
print(f"姓名：{applicant_user}")
print(f"公司：{company_name}")
print(f"办理类型：{apply_type}")
print(f"状态：{apply_status}")
print(f"编号：{apply_id}")


apply_days=10
complete_day=6
remaining_days=apply_days-complete_day

print(f"规定办理天数：{apply_days}")
print(f"完成天数：{complete_day}")
print(f"剩余完成天数：{remaining_days}")