class Car:
    def __init__(self):
        self.color = input("Enter car color =")
        self.type = input("Enter fuel type =")
        self.milage = float(input("Enter milage ="))
        self.seat_capacity = int(input("Enter seat capacity ="))

    def show_base_info(self):
        print(f"Color = {self.color}")
        print(f"Type = {self.type}")
        print(f"Milage = {self.milage}")
        print(f"Seat Capacity = {self.seat_capacity}")


class Audi(Car):
    def __init__(self):
        super().__init__()
        self.is_electric = input("Is electric =")
        self.city = input("Enter city =")

    def show_audi_info(self):
        self.show_base_info()
        print(f"Electric = {self.is_electric}")
        print(f"City = {self.city}")

    def show_full_info(self):
        self.show_base_info()
        self.show_audi_info()


c1 = Audi()
c1.show_full_info()
