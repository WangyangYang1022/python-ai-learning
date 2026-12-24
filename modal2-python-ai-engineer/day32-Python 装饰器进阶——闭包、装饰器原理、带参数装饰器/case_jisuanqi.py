# 编写 create_accumulator(initial_value) 函数。
# - 接收初始值。
# - 返回一个内部函数。
# - 每调用一次内部函数，接收一个数字并累加。
# - 返回当前累计结果。

def create_accumulator(value):
    result = value

    def inner(n_value):
        nonlocal result
        result = result + n_value
        return result

    return inner


ace = create_accumulator(10)
print(ace(5))
print(ace(25))
