class OpenAi:
    def chat(self,message):
        return f"OpenAi正在执行：{message}"

class DeepSeekModal:
    def chat(self,message):
        return f"DeepSeek正在执行：{message}"

class Qwen:
    def chat(self,message):
        return f"Qwen正在执行：{message}"

open_ai=OpenAi()
deepseek_modal=DeepSeekModal()
qwen_modal=Qwen()
def ask_ai(modal,message):
    return modal.chat(message)


print(ask_ai(open_ai,"什么是Python?"))
print(ask_ai(deepseek_modal,"什么是Python?"))
print(ask_ai(qwen_modal,"什么是Python?"))
