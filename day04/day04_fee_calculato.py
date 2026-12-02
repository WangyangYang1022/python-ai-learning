# 基础服务费用：100 元。
# 每增加一项材料处理费用：20 元。
# 材料处理数量超过 5 项，额外收取 50 元。

base_money=100

each_money=20

other_money=0

material_count = 6

if material_count>5:
    other_money=50
else:
    other_money=0

f_money=base_money+each_money*6+other_money

print(f"最终的金额是：{f_money}")

