class User:
    def __init__(self, username, email, password, balance,phone_number):
        self.username = username
        self.email = email
        self.password = password
        self.balance = balance
        self.phone_number = phone_number

    def display_info(self):
        return f"Username: {self.username}, Email: {self.email}, Phone Number: {self.phone_number},Balance: {self.balance}"
    def update_balance(self, amount):
        self.balance += amount
