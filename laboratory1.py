
class Phone:
    def __init__(self, brand, model, price):
        self.brand = brand   
        self.model = model   
        self.price = price   


class User:
    def __init__(self, name, phone_model):
        self.name = name
        self.phone_model = phone_model

    def call(self, person):
        print(self.name + " телефонує до " + person + " з телефону " + self.phone_model)


  
my_phone = Phone("Samsung", "S23", 30000)
print("Телефон: " + my_phone.brand + " " + my_phone.model)
print("Ціна: " + str(my_phone.price) + " грн")

print("-" * 20)


me = User("Андрій", "Samsung A54")

me.call("Мами")