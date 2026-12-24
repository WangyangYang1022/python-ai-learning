def outer():
    message = "Hello Python"

    def inner():
        print(message)

    return inner


func = outer()
print(func.__closure__[0].cell_contents)

func()