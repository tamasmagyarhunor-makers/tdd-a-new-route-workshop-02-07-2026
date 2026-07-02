class Toy:
    def __init__(self, id, name, colour):
        self.id = id
        self.name = name
        self.colour = colour

    def __eq__(self, other):
        return self.__dict__ == other.__dict__
    
    def __repr__(self):
        return f"Toy({self.id}, {self.name}, {self.colour})"
