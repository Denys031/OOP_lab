import requests

class ApiClient:
    """Base API client for weather services."""
    def __init__(self, base_url: str) -> None:
        """Initialize with base URL."""
        self.base_url = base_url

    def fetch(self, params: dict) -> dict:
        """Fetch data from API."""
        raise NotImplementedError("Subclasses must implement fetch()")

class GuestClient(ApiClient):
    """Client for anonymous users with basic access."""
    def fetch(self, params: dict) -> dict:
        """Perform a simple GET request."""
        response = requests.get(self.base_url, params=params)
        return response.json()

class AdminClient(ApiClient):
    """Admin client with a private access token."""
    def __init__(self, base_url: str, token: str) -> None:
        """Initialize with token encapsulation."""
        super().__init__(base_url)
        self.__token = token # Private attribute (encapsulation)

    def fetch(self, params: dict) -> dict:
        """Perform request with admin token."""
        params["apikey"] = self.__token
        response = requests.get(self.base_url, params=params)
        return response.json()