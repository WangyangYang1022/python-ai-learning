class AIConfigure:
    def __init__(self, temperature):
        self.temperature = temperature

    @property
    def temperature(self):
        return self.__temperature

    @temperature.setter
    def temperature(self, temperature):
        if not isinstance(temperature, (int, float)):
            raise TypeError("请指定数字")

        if temperature < 0 or temperature > 2:
            raise ValueError("请选择0-2之间的数字")
        self.__temperature = temperature


ai_config = AIConfigure(1)
print(ai_config.temperature)
ai_config.temperature=1.8
print(ai_config.temperature)
