from lib.toy import Toy

def test_toy_instantiates():
    toy = Toy(13, 'Teddy', 'brown')

    assert toy.id == 13
    assert toy.name == 'Teddy'
    assert toy.colour == 'brown'

def test_toy_equals_with_same_attributes():
    toy = Toy(13, 'Teddy', 'brown')
    toy2 = Toy(13, 'Teddy', 'brown')

    assert toy == toy2

def test_toy_formats_nicely():
    toy = Toy(13, 'Teddy', 'brown')

    assert str(toy) == "Toy(13, Teddy, brown)"