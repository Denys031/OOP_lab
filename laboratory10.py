class Transport:
    """Base class for all transport types."""
    def move(self) -> str:
        """Move the transport."""
        return "The vehicle moves in a generic way."

class Car(Transport):
    """Represent a car."""
    def move(self) -> str:
        """Override move for a car."""
        return "The car drives on the road."

class Bike(Transport):
    """Represent a bike."""
    def move(self) -> str:
        """Override move for a bike."""
        return "The bike pedals along the path."

class Boat(Transport):
    """Represent a boat."""
    def move(self) -> str:
        """Override move for a boat."""
        return "The boat sails through the water."


vehicles: list[Transport] = [Car(), Bike(), Boat()]
for v in vehicles:
    print(v.move())


class Scooter:
    """Independent class representing a scooter."""
    def move(self) -> str:
        """Move the scooter."""
        return "The scooter scoots around."

def start_journey(vehicle) -> None:
    """Perform movement on any object that has a move() method."""
    print(f"Journey update: {vehicle.move()}")


start_journey(Car())
start_journey(Scooter())



class TransportMath:
    """Utility class for transport calculations."""
    def calculate_distance(self, *args: float) -> float:
        """Simulate method overloading using *args to calculate total distance."""
        return sum(args)

math_tool = TransportMath()
print(f"2 points: {math_tool.calculate_distance(10.5, 20.0)}")
print(f"4 points: {math_tool.calculate_distance(5.0, 10.0, 15.5, 20.0)}")



class Vector2D:
    """Represent a 2D vector for coordinates or offsets."""
    def __init__(self, x: float, y: float) -> None:
        """Initialize x and y coordinates."""
        self.x = x
        self.y = y

    def __add__(self, other: "Vector2D") -> "Vector2D":
        """Overload the + operator for vector addition[cite: 782]."""
        return Vector2D(self.x + other.x, self.y + other.y)

    def __str__(self) -> str:
        """User-friendly representation."""
        return f"Vector({self.x}, {self.y})"

v1 = Vector2D(10, 20)
v2 = Vector2D(5, 5)
print(f"Operator polymorphism: {v1 + v2}")

