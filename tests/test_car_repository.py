from lib.car_repository import CarRepository
from lib.car import Car

def test_get_all_cars(db_connection): # See conftest.py to learn what `db_connection` is.
    db_connection.seed("seeds/cars_store.sql") # Seed our database with some test data
    repository = CarRepository(db_connection) # Create a new BookRepository

    cars = repository.all() # Get all books

    # Assert on the results
    assert cars == [
      Car(1, 'Mazda', 'MX5'),
      Car(2, 'Porsche', '911'),
      Car(3, 'Mini', 'Cooper'),
      Car(4, 'Chevrolet', 'Camaro 1988')
    ]