class Product:
    """
    A class to represent a product with price management.
    """
    category: str = "General Goods"

    def __init__(self, name: str, price: float) -> None:
        """
        Initialize the product instance.
        """
        self.name: str = name
        self._price: float = price  

    @property
    def price(self) -> float:
        """
        Getter: Returns the current price of the product [cite: 505-507].
        """
        return self._price

    @price.setter
    def price(self, value: float) -> None:
        """
        Setter: Updates the price if it is a positive value [cite: 509-514].
        """
        if value > 0:
            self._price = value
        else:
            raise ValueError("Price must be a positive value! [cite: 515]")

    @price.deleter
    def price(self) -> None:
        """
        Deleter: Removes the price attribute [cite: 516-520].
        """
        print(f"Deleting price for {self.name}...")
        del self._price

    def get_info(self) -> str:
        """
        Instance method: Returns basic information about the product using self.
        """
        return f"Product: {self.name}, Price: {self.price:.2f} UAH"

    @classmethod
    def from_usd(cls, name: str, price_usd: float, rate: float) -> "Product":
        """
        Class method: Creates a product instance by converting USD to local currency[cite: 488, 494].
        """
        calculated_price = price_usd * rate
        return cls(name, calculated_price) 

    @staticmethod
    def is_expensive(price: float) -> bool:
        """
        Static method: Checks if a price is considered high [cite: 478-480].
        """
        return price > 10000.0


item1 = Product("Coffee Maker", 4500.0)
print(item1.get_info())


item1.price = 4800.0
print(f"New price: {item1.price} UAH")


item2 = Product.from_usd("Microwave", 120, 41.2)
print(item2.get_info())


print(f"Is 15000 expensive? {Product.is_expensive(15000.0)}")


del item1.price