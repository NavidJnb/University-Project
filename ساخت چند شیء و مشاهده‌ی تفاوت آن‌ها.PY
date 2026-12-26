ev = ElectricCar("Tesla", "Model 3", 2024, "white", 75)
gas = GasolineCar("Toyota", "Corolla", 2022, "silver", 50)
truck = Truck("Volvo", "FH", 2021, "blue", 12000)

ev.start()
ev.charge(5)
ev.move()

gas.start()
gas.refuel(30)
gas.accelerate(40)
print(gas.show_info(), gas.speed)

truck.load(5000)
truck.move()


