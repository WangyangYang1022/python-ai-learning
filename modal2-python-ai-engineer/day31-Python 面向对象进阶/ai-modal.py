class AIModal:
    def __init__(self,name,temperature):
        self.name=name
        self.temperature=temperature

class DeepSeekModal(AIModal):
    def  __init__(self,name,temperature,key):
        super().__init__(name,temperature)
        self.key=key

modal=DeepSeekModal("deepseek",0.7,"test-key")
print(modal.name)
print(modal.key)
print(modal.temperature)