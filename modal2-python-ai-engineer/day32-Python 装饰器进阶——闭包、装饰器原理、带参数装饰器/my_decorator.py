def my_decorator(func):
    def action():
        print("准备开始执行")
        func()
        print("执行已经结束了")

    return action

@my_decorator
def say_hello():
    print("hello my dear")


# my_decorator(say_hello)()
say_hello()