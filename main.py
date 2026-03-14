class Human:
    def __init__(self, name = 'Human'):
        self.name = name

class Auto:
    def __init__(self, brand = 'Auto'):
        self.brand = brand
        self.passengers=[]

    def add_passenger(self, passenger):
        self.passengers.append(passenger)

    def print_passengers(self):
        if self.passengers != []:
            for passenger in self.passengers:
                print(passenger.name)

nick=Human('Nick')
kate=Human('Kate')
car=Auto('BMW')
car.add_passenger(nick)
car.add_passenger(kate)
car.print_passengers()
