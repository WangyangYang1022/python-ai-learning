# double = create_multiplier(2)
# triple = create_multiplier(3)
#
# print(double(10))  # 20
# print(triple(10))  # 30

def create_multiplier(value):
    result=value

    def chengfa(n_value):
        return result*n_value

    return chengfa


double = create_multiplier(2)
triple = create_multiplier(3)

print(double(10))  # 20
print(triple(10))  # 30