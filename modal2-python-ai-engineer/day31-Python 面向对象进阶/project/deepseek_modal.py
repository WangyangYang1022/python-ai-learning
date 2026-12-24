from base_modal import BaseModal
from ai_config import AIConfig


class DeepSeekModal(BaseModal):
    def __init__(self, modal_name, aiconfig: AIConfig):
        super().__init__(modal_name, aiconfig)

    def chat(self, message):
        return {"modal_name": self.modal_name, "answer": f"deepseek正在处理：{message}"}
