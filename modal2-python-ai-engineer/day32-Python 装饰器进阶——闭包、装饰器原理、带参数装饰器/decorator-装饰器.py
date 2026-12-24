def say_hello():
    print("Hello python")


print(type(say_hello))

func=say_hello
func()

def execute(function):
    function()

execute(say_hello)