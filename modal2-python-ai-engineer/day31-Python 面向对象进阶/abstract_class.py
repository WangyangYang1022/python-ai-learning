from abc import ABC,abstractclassmethod

class AIModal(ABC):
     @abstractclassmethod
     def chat(cls):
         pass

class DeepSeekModal(AIModal):
    def chat(self):
        return "deepseek正在和你聊天"

class Qwen(AIModal):
    def chat(self):
        return "千问正在和你聊天"

deep=DeepSeekModal()
qwen=Qwen()

print(deep.chat())
print(qwen.chat())
