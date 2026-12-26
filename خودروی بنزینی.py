class GasolineCar(Vehicle):
    def __init__(self, make, model, year, color, tank_capacity):
        super().__init__(make, model, year, color)
        self.tank_capacity = tank_capacity
        self.fuel_level = 0

    def refuel(self, amount):
        if amount <= 0:
            return
        self.fuel_level = min(
            self.tank_capacity,
            self.fuel_level + amount
        )