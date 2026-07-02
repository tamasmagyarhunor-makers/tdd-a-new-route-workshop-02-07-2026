from lib.toy_repository import ToyRepository
from lib.toy import Toy

def test_toy_repository_all(db_connection):
    db_connection.seed('seeds/toys.sql')

    repo = ToyRepository(db_connection)

    toys = repo.all()

    assert toys == [
        Toy(1, "Teddy", "brown"),
        Toy(2, "ball", "pink"),
        Toy(3, "Barbie", "white")
    ]
