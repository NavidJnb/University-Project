class ElectricCar(Vehicle):
    def __init__(self, make, model, year, color, battery_kwh):
        super().__init__(make, model, year, color)
        self.battery_kwh = battery_kwh
        self.charge_level = 100

    def charge(self, amount):
        self.charge_level = min(100, self.charge_level + amount)