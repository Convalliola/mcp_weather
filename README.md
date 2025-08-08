# Weather Project

A comprehensive weather application that provides weather forecasts, alerts, and clothing recommendations using multiple weather APIs. This project is built with FastMCP (Model Context Protocol) and supports both English and Russian interfaces.

## Features

### 🌤️ Weather Forecasts
- Get detailed weather forecasts for any location using coordinates
- Supports both US National Weather Service (NWS) and OpenWeatherMap APIs
- Provides temperature, wind, humidity, and detailed weather descriptions

### ⚠️ Weather Alerts
- Retrieve active weather alerts for US states
- Includes severity levels, area descriptions, and safety instructions
- Real-time alert monitoring

### 👕 Clothing Recommendations
- Smart clothing suggestions based on current weather conditions
- Considers temperature, wind chill, and precipitation
- Available in Russian interface

### 🧮 Calculator Tool
- Simple mathematical operations (add, subtract, multiply, divide)
- Integrated as an MCP tool for easy access

## Installation

### Prerequisites
- Python 3.12 or higher
- pip or uv package manager

### Setup
1. Clone the repository:
```bash
git clone <repository-url>
cd weather
```

2. Install dependencies:
```bash
# Using pip
pip install -r requirements.txt

# Or using uv (recommended)
uv sync
```

## Usage

### Running the Weather Service

#### US Weather Service (English)
```bash
python weather.py
```

#### Russian Weather Service
```bash
python ruweather.py
```

#### Calculator Tool
```bash
python calculator.py
```

### API Endpoints

#### Get Weather Alerts (US)
```python
# Get alerts for California
alerts = await get_alerts("CA")
```

#### Get Weather Forecast
```python
# Get forecast for New York City coordinates
forecast = await get_forecast(40.7128, -74.0060)
```

#### Get Clothing Recommendations (Russian)
```python
# Get clothing advice for Moscow coordinates
clothing = await get_dressed(55.7558, 37.6176)
```

#### Simple Math Operations
```python
# Perform calculations
result = simple_math(10, 5, "add")      # Returns 15.0
result = simple_math(20, 4, "divide")   # Returns 5.0
```

## API Documentation

### Weather Tools

#### `get_alerts(state: str) -> str`
Retrieves active weather alerts for a US state.

**Parameters:**
- `state`: Two-letter state code (e.g., 'CA', 'TX', 'NY')

**Returns:**
- Formatted string with alert information including event type, area description, severity, and instructions

#### `get_forecast(latitude: float, longitude: float) -> str`
Gets weather forecast for a specific location.

**Parameters:**
- `latitude`: Latitude coordinate
- `longitude`: Longitude coordinate

**Returns:**
- Detailed forecast including temperature, wind, and weather conditions

#### `get_dressed(latitude: float, longitude: float) -> str`
Provides clothing recommendations based on current weather (Russian interface).

**Parameters:**
- `latitude`: Latitude coordinate
- `longitude`: Longitude coordinate

**Returns:**
- Clothing recommendations in Russian

### Calculator Tools

#### `simple_math(a: float, b: float, operation: str) -> float`
Performs basic mathematical operations.

**Parameters:**
- `a`: First number
- `b`: Second number
- `operation`: One of "add", "subtract", "multiply", "divide"

**Returns:**
- Result of the mathematical operation

## Configuration

### API Keys
The Russian weather service uses OpenWeatherMap API. You may need to update the API key in `ruweather.py`:

```python
API_KEY = "your_openweathermap_api_key_here"
```

### Weather Services
- **US Weather**: Uses National Weather Service (NWS) API (free, no key required)
- **Russian Weather**: Uses OpenWeatherMap API (requires API key)

## Project Structure

```
weather/
├── main.py              # Main entry point
├── weather.py           # US weather service (NWS API)
├── ruweather.py         # Russian weather service (OpenWeatherMap API)
├── calculator.py        # Simple calculator tool
├── pyproject.toml       # Project configuration
├── uv.lock             # Dependency lock file
└── README.md           # This file
```

## Dependencies

- `httpx>=0.28.1`: HTTP client for API requests
- `mcp[cli]>=1.8.0`: Model Context Protocol framework

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).

## Support

For issues and questions, please open an issue on the project repository.
