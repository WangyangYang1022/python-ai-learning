from base_modal import BaseModal
from ai_config import AIConfig


class OpenAIModal(BaseModal):
    def __init__(self, modal_name, aiconfig: AIConfig):
        super().__init__(modal_name, aiconfig)

    def chat(self, message):
        return {"model_name": self.modal_name, "answer": f"openai正在处理：{message}"}
