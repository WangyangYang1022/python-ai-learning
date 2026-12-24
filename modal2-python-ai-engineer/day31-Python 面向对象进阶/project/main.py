from open_ai_modal import OpenAIModal

from deepseek_modal import DeepSeekModal

from modal_manager import ModalManager

from ai_config import AIConfig

openai_config=AIConfig("openai-key",5)
openai=OpenAIModal("openai2",openai_config)

deepseek_config=AIConfig("deep-key",0.2)

deepseek_modal=DeepSeekModal("deepseek2",deepseek_config)

modal=ModalManager()

print("项目中正在运行的模型清单：",modal.get_modal_list())
modal.register_modal("openai",openai)
modal.register_modal("deepseek2",deepseek_modal)
print("项目中正在运行的模型清单2：",modal.get_modal_list())

print(modal.chat("openai","this is a demo test"))
print(modal.chat("deepseek2","deep seek is king"))
