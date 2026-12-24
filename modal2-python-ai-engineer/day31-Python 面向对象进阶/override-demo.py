class AIModal:
    def chat(self,message):
        return "默认模型执行聊天功能"

class DeepSeekModal(AIModal):
    def chat(self,message):
        return f"DeepSeek模型正在执行聊天功能：{message}"


modal=DeepSeekModal()
return_message=modal.chat("什么是Agent")
print(return_message)