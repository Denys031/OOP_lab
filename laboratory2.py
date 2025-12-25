class City:
    """
    A class to represent a city.

    Attributes:
        country (str): The name of the country (class attribute).
    """
    
    country = "Ukraine"  

    def __init__(self, name, population, coordinates):
        """
        Initialize the city with its specific data.

        Args:
            name (str): The name of the city.
            population (int): The number of people living there.
            coordinates (tuple): Latitude and longitude as a tuple.
        """
        self.name = name                
        self.population = population    
        self.coordinates = coordinates  

    def info(self):
        """Display information about the city."""
        print(f"City: {self.name}, Country: {self.country}")
        print(f"Population: {self.population}, Coordinates: {self.coordinates}")

    def move(self, dlat, dlon):
        """
        Change the city coordinates by a given offset.

        Args:
            dlat (float): Latitude offset.
            dlon (float): Longitude offset.
        """
        new_lat = self.coordinates[0] + dlat
        new_lon = self.coordinates[1] + dlon
        self.coordinates = (new_lat, new_lon)
        print(f"New coordinates for {self.name}: {self.coordinates}")

# Створення об'єктів та демонстрація [cite: 59]
kyiv = City("Kyiv", 2800000, (50.45, 30.52))
lviv = City("Lviv", 720000, (49.83, 24.02))

kyiv.info() 
lviv.move(0.05, -0.02) 

class LandPlot:
    """
    A class to represent a land plot.

    Attributes:
        base_rate_uah_per_ha (int): Base tax rate per hectare (class attribute).
    """
    
    base_rate_uah_per_ha = 1000  

    def __init__(self, cadastral_number, area_ha, category):
        """
        Initialize the land plot.

        Args:
            cadastral_number (str): Unique cadastral ID.
            area_ha (float): Area of the plot in hectares.
            category (str): Purpose of the land (e.g., residential).
        """
        self.cadastral_number = cadastral_number 
        self.area_ha = area_ha                   
        self.category = category                 

    def info(self):
        """Display information about the land plot."""
        print(f"Plot {self.cadastral_number} ({self.category}), Area: {self.area_ha} ha")

    def calculate_tax(self, category_coeff):
        """
        Calculate the land tax based on area, rate, and coefficient.

        Args:
            category_coeff (float): Coefficient based on land category.

        Returns:
            float: Total tax amount.
        """
        # Tax = area * base_rate * coefficient 
        tax = self.area_ha * self.base_rate_uah_per_ha * category_coeff
        return tax

# Створення об'єктів та розрахунок податку [cite: 73]
plot1 = LandPlot("123:45", 2.0, "Agricultural")
plot2 = LandPlot("678:90", 0.1, "Residential")

print(f"Tax for Plot 1: {plot1.calculate_tax(1.5)} UAH")
print(f"Tax for Plot 2: {plot2.calculate_tax(2.5)} UAH")