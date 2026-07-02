from lib.car import Car

def test_car_instantiates():
    car = Car(1, 'Mazda', 'MX5')

    assert car.id == 1
    assert car.make == 'Mazda'
    assert car.model == 'MX5'

def test_car_equals_another_car_with_same_attributes():
    car = Car(1, 'Mazda', 'MX5')
    car2 = Car(1, 'Mazda', 'MX5')

    assert car == car2

def test_car_formats_nicely():
    car = Car(1, 'Mazda', 'MX5')

    assert str(car) == "Car(1, Mazda, MX5)"
