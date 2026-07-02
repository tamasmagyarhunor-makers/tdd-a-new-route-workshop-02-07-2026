from lib.toy import Toy

class ToyRepository:
    def __init__(self, conn):
        self.conn = conn

    def all(self):
        rows = self.conn.execute("SELECT * FROM toys")

        toys = []

        for row in rows:
            toy = Toy(row['id'], row['name'], row['colour'])
            toys.append(toy)
        
        return toys