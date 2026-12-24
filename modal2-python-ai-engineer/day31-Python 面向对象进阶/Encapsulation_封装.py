class AIConfigure:
    def __init__(self,name):
        self.name=name
        self._base_url="http://example.com"
        self.__key="demo-test"


ai_config=AIConfigure('deepseek')
print(ai_config.name)
print(ai_config._base_url)
print(ai_config._AIConfigure__key)
