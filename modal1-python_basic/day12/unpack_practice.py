application = (
    "JKX2026001",
    "张三",
    "长宁区",
    7,
    ["备案申请表.pdf", "营业执照.pdf", "书面方案.pdf"]
)
ids,name,quname,status,*files=application
# 解包获取申请编号。
print(ids)

# 解包获取申请人姓名。
print(name)

# 解包获取所属区域。
print(quname)

# 解包获取申请状态。
print(status)

# 解包获取全部材料。
print(*files)
print(files)


# 交换申请人姓名与所属区域变量，观察结果。
name,quname=quname,name
print(quname)
print(name)


iters=iter(application)
print(next(iters))
print(next(iters))
print(next(iters))
print(next(iters))
print(next(iters))
print(next(iters))
