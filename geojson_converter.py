import json

class GeoJsonConverter:
    """
    Converts validated API data to GeoJSON format.
    """
    def __init__(self, data: dict) -> None:
        """
        Initialize with data from the validator.
        """
        self.data = data

    def to_feature(self) -> dict:
        """
        Convert weather data to a GeoJSON Feature.
        """
        
        lon = self.data["longitude"]
        lat = self.data["latitude"]
        temp = self.data["current_weather"]["temperature"]
        
        return {
            "type": "Feature",
            "geometry": {
                "type": "Point", 
                "coordinates": [lon, lat]
            },
            "properties": {
                "temperature": temp,
                "city": "Lviv"
            }
        }

    def save(self, path: str) -> None:
        """
        Save the resulting GeoJSON to a file[cite: 1069, 1073].
        """
        with open(path, "w") as f:
            json.dump(self.to_feature(), f, indent=4)