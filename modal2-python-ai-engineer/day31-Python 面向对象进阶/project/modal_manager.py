class ModalManager:
    def __init__(self):
        self.modals={}

    def register_modal(self,name,modal):
        self.modals[name]=modal

    def chat(self,name,message):
        if name not in self.modals:
            raise ValueError(f"模型不存在：{name}")

        modal=self.modals[name]

        return modal.chat(message)

    def get_modal_list(self):
        return list(self.modals.keys())
