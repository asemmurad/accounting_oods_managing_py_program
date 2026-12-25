import User

class Costumer(User):
    def __init__(self, name, email, address, debt, balance, phone_number, password):
        super().__init__(name, email, balance, phone_number, password)
        self.address = address
        self.debt = debt