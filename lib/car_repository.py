from lib.car import Car

class CarRepository:
    def __init__(self, connection):
        self.conn = connection

    def all(self):
        cars_rows = self.conn.execute("SELECT * FROM cars")

        cars = []

        for car_row in cars_rows:
            car = Car(car_row['id'], car_row['make'], car_row['model'])
            cars.append(car)
        
        return cars