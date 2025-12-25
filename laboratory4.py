class Building:
    """
    A class to represent a building with spatial coordinates.
    """
    category: str = "Real Estate"

    def __init__(
        self, name: str, floors: int, area: float, lat: float, lon: float
    ) -> None:
        """
        Initialize the building with its name, floors, area, and coordinates.
        """
        self.name: str = name
        self.floors: int = floors
        self.area: float = area
        self.lat: float = lat
        self.lon: float = lon

    def area_per_floor(self) -> float:
        """
        Calculate the average area for each floor.
        """
        return self.area / self.floors

    def get_coordinates(self) -> str:
        """
        Return the spatial location of the building as a formatted string.
        """
        return f"Latitude: {self.lat}, Longitude: {self.lon}"

    def is_skyscraper(self) -> bool:
        """
        Check if the building is a skyscraper (more than 20 floors).
        """
        return self.floors > 20

    def __str__(self) -> str:
        """
        Return a user-friendly string representation of the building.
        """
        return f"Building '{self.name}' at {self.lat}, {self.lon}"

    def __repr__(self) -> str:
        """
        Return a formal developer-focused representation of the building.
        """
        return (
            f"Building(name='{self.name}', floors={self.floors}, "
            f"area={self.area}, lat={self.lat}, lon={self.lon})"
        )

    def __eq__(self, other: object) -> bool:
        """
        Compare two buildings based on their total area.
        """
        if not isinstance(other, Building):
            return False
        return self.area == other.area
    


b1 = Building("Sky Tower", 35, 12000.5, 50.4501, 30.5234)
b2 = Building("Old Library", 2, 850.0, 50.4485, 30.5111)


print(f"User view (__str__): {b1}")
print(f"Developer view (__repr__): {repr(b1)}")
print(f"Area per floor: {b1.area_per_floor():.2f} m2")
print(f"Location: {b1.get_coordinates()}")
print(f"Is skyscraper: {b1.is_skyscraper()}")
print(f"Are buildings equal in area: {b1 == b2}")


print("\nObject Structure (dir):", dir(b1))
print(f"Class: {b1.__class__}")
print(f"Doc: {Building.__doc__}")
print(f"Dictionary of attributes: {b1.__dict__}")