class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Temperature cannot be below -273.15°C (Absolute Zero)")
        self._celsius = value

    @property
    def kelvin(self):
        return self._celsius + 273.15

temp = Temperature(25)
print(f"Celsius: {temp.celsius}, Kelvin: {temp.kelvin}")
# temp.celsius = -300  # -> ValueError 
# temp.kelvin = 300    # -> Error, read-only 
