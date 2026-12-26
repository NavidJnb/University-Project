class Vehicle:
    def __init__(self, make, model, year, color):
        self.make = make
        self.model = model
        self.year = year
        self.color = color
        self.speed = 0
        self.is_on = False
        self.fuel_level = 0 

    def start(self):
        self.is_on = True
        print(f"{self.make} {self.model} روشن شد.")

    def accelerate(self, amount):
        self.speed += amount
        print(f"سرعت به {self.speed} km/h افزایش یافت.")

    def move(self):
        print("خودرو در حال حرکت است.")

    def show_info(self):
        return f"{self.make} {self.model} ({self.year}) - رنگ: {self.color}"


class HybridCar(Vehicle):
    def __init__(self, make, model, year, color, battery_kwh, tank_capacity):
        super().__init__(make, model, year, color)
        self.battery_kwh = battery_kwh
        self.tank_capacity = tank_capacity
        self.charge_level = 100  
        self.fuel_level = 0      

    def charge(self, amount):
        if amount <= 0:
            print("مقدار شارژ باید مثبت باشد.")
            return
        self.charge_level = min(100, self.charge_level + amount)
        print(f"سطح شارژ باتری: {self.charge_level}%")

    def refuel(self, amount):
        if amount <= 0:
            print("مقدار سوخت باید مثبت باشد.")
            return
        self.fuel_level = min(self.tank_capacity, self.fuel_level + amount)
        print(f"سوخت فعلی: {self.fuel_level} لیتر از {self.tank_capacity} لیتر")

    def move(self):
        if self.charge_level > 0:
            print("خودروی هیبریدی با موتور برقی و بی‌صدا حرکت می‌کند.")
        elif self.fuel_level > 0:
            print("باتری خالی است؛ خودروی هیبریدی با موتور بنزینی حرکت می‌کند.")
        else:
            print("شارژ و سوخت هر دو تمام شده‌اند؛ خودرو نمی‌تواند حرکت کند!")

    def accelerate(self, amount):
        if self.charge_level <= 0 and self.fuel_level <= 0:
            print("انرژی (شارژ/سوخت) وجود ندارد؛ امکان افزایش سرعت نیست.")
            return
        self.speed += amount
        print(f"سرعت به {self.speed} km/h افزایش یافت.")



hybrid = HybridCar("Toyota", "Prius", 2024, "white", battery_kwh=8.8, tank_capacity=43)

hybrid.start()
hybrid.charge(20)
hybrid.refuel(15)
hybrid.show_info()
print(hybrid.show_info())

hybrid.move()
hybrid.accelerate(50)
hybrid.move()