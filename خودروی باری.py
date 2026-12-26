class Truck(Vehicle):
    def __init__(self, make, model, year, color, max_load):
        super().__init__(make, model, year, color)
        self.max_load = max_load
        self.current_load = 0

    def load(self, weight):
        if weight <= 0:
            return False
        if self.current_load + weight > self.max_load:
            print("ظرفیت بار کافی نیست")
            return False
        self.current_load += weight
        return True

    def unload(self):
        self.current_load = 0


