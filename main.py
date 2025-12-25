from api_client import GuestClient
from validator import ApiResponseValidator
from geojson_converter import GeoJsonConverter

def main() -> None:
    """
    Main integration script to run the weather data processing pipeline.
    """
   
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": 49.84, 
        "longitude": 24.03, 
        "current_weather": True
    }

    print("--- Starting API Request ---")
   
    client = GuestClient(url)
    try:
        raw_data = client.fetch(params)
    except Exception as e:
        print(f"Error fetching data: {e}")
        return

   
    validator = ApiResponseValidator()
    validator.data = raw_data  
    
    if validator.is_valid():
        print("Data is valid. Starting GeoJSON conversion...")
        
        
        converter = GeoJsonConverter(validator.data)
        file_name = "lviv_weather.geojson"
        converter.save(file_name)
        

        print("\n--- Summary ---")
        print(f"Location: Lviv ({raw_data['latitude']}, {raw_data['longitude']})")
        print(f"Temperature: {raw_data['current_weather']['temperature']}°C")
        print(f"File created: {file_name}")
    else:
        print("Error: API response is missing required spatial or weather data.")

if __name__ == "__main__":
    main()