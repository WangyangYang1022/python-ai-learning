class AIConfig:
    def __init__(self, key, temperature=0.7):
        self.key = key
        self._temperature = temperature

    @property
    def temperature(self):
        return self._tempetature

    @temperature.setter
    def temperature(self, temperature):
        if not isinstance(temperature, (int, float)):
            raise TypeError("只能是数字")
        if temperature <= 0 or temperature > 2:
            raise ValueError("只能是0-2之间的数据")

        return self._temperature
