class Parent:
    def __init__(self, name):
        self.name = name

    def get_name(self):
        return self.name


class Child(Parent):
    pass


child = Child("aa")
print(child.get_name())


class AIModal:
    def __init__(self, name):
        self.name = name

    def get_modal_name(self):
        return f"当前模型是：{self.name}"


class DeepSeekModal(AIModal):
    def chat(self, message: str) -> str:
        return f"当前正在处理：{message}"


deepseek_modal = DeepSeekModal("DeepSeek")

print(deepseek_modal.get_modal_name())
print(deepseek_modal.chat("什么是RAG？"))
