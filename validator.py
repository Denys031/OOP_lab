class ApiResponseValidator:
    """Class to validate the structure of API weather data."""
    def __init__(self) -> None:
        """Initialize with empty data."""
        self._data = None

    @property
    def data(self) -> dict:
        """Getter for response data."""
        return self._data

    @data.setter
    def data(self, value: dict) -> None:
        """Setter with type validation."""
        if not isinstance(value, dict):
            raise ValueError("Data must be a dictionary")
        self._data = value

    def is_valid(self) -> bool:
        """Check if required keys exist in the response."""
        required_keys = ["latitude", "longitude", "current_weather"]
        return all(key in self._data for key in required_keys)