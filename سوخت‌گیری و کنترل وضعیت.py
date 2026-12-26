class Vehicle:
    def refuel(self, amount):
        if amount <= 0:
            print("مقدار باید مثبت باشد")
            return
        self.fuel_level += amount
        print(f"سوخت فعلی: {self.fuel_level} لیتر")