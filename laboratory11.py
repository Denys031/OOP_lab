class Animal:
    """Base class for the IS-A relationship example."""
    def eat(self) -> None:
        """General eating method."""
        print("Animal is eating...")

class Dog(Animal):
    """Subclass representing a Dog (Dog IS-A Animal)."""
    def bark(self) -> None:
        """Specific barking method."""
        print("Dog says: Woof!")

class Engine:
    """Class representing an engine for the HAS-A example."""
    def start(self) -> str:
        """Start the engine."""
        return "Engine started"

class Car:
    """Class representing a car (Car HAS-A Engine)."""
    def __init__(self, engine_type: str = "Standard") -> None:
        
        self.engine = Engine()
        self.engine_type = engine_type

class Geometry:
    """Class representing spatial coordinates."""
    def __init__(self, coordinates: list[tuple[float, float]]) -> None:
        """Initialize with a list of coordinate points."""
        self.coordinates = coordinates

class Feature:
    """Class representing a GIS feature (Composition with Geometry)."""
    def __init__(self, fid: int, coords: list[tuple[float, float]]) -> None:
        """Initialize Feature with internal Geometry creation."""
        self.fid = fid
        
        self.geometry = Geometry(coords)

    def describe(self) -> None:
        """Print feature details."""
        vertices = len(self.geometry.coordinates)
        print(f"Feature ID: {self.fid}, Vertices: {vertices} ")

class Layer:
    """Base class for map layers."""
    def __init__(self, name: str) -> None:
        """Initialize layer with a name."""
        self.name = name
        self.features: list[Feature] = []

    def add_feature(self, feature: Feature) -> None:
        """Add a feature to the layer."""
        self.features.append(feature)

class MapProject:
    """Class representing a GIS project (Aggregation with Layers)."""
    def __init__(self, title: str) -> None:
        """Initialize project with an empty layer list."""
        self.title = title
        self.layers: list = [] 

    def add_layer(self, layer: Layer) -> None:
        """Add an existing layer to the project."""
        self.layers.append(layer)

    def list_info(self) -> None:
        """Print project information."""
        print(f"Project: {self.title}")
        for layer in self.layers:
            print(f"- Layer: {layer.name}, Features: {len(layer.features)}")

class WebLayer:
    """Duck typing example: not a Layer subclass but has draw() ."""
    def draw(self) -> None:
        """Simulate drawing a web layer."""
        print("Drawing WebLayer from URL...")



feat1 = Feature(fid=101, coords=[(0.0, 0.0), (1.0, 1.0), (1.0, 0.0)])


v_layer = Layer("Roads")
v_layer.add_feature(feat1)


my_map = MapProject("City Map")
my_map.add_layer(v_layer)


my_map.list_info()