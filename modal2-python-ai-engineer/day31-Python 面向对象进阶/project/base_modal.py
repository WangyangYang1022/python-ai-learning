from abc import ABC,abstractclassmethod
from ai_config import AIConfig
class BaseModal(ABC):
    def __init__(self,modal_name,aiconfig:AIConfig):
        self.modal_name=modal_name
        self.aiconfig=aiconfig
    @abstractclassmethod
    def chat(cls,message):
        pass

    def get_info(self):
        return {"modal_name":self.modal_name,"temperature":self.aiconfig.temperature}