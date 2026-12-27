class Product:
    def __init__(self, name, price, quantity, category, ID):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.category = category
        self.ID = ID
    def display_stock(self):
        return print(f"Product Name: {self.name}\nPrice: {self.price}\nQuantity: {self.quantity}\nCategory: {self.category}\nID: {self.ID}"  )  