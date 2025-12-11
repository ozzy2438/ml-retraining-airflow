# Data Source Integration Guide

## Priority Data Sources

### P0 - Implement First
- **CDC Flu/COVID Surveillance** - Real-time disease tracking
- **Weather Forecasts** - Temperature, humidity, air quality
- **Emergency Department Wait Times** - Current system load

### P1 - High Value
- **Google Trends** - Symptom search patterns
- **Local Events** - Concerts, sports, festivals
- **Vaccination Rates** - Regional immunization data

## Access Methods

| Data Source | API/Access | Python Library | Cost | Update Frequency |
|------------|-----------|----------------|------|------------------|
| CDC Flu/COVID | FluView API | cdcfluview | Free | Weekly |
| Weather | OpenWeatherMap | pyowm | Free (limited) | Hourly |
| Google Trends | pytrends | pytrends | Free | Daily |
| Demographics | Census Bureau | census | Free | Annual |

## Setup Steps

1. **Get API Keys**
   - OpenWeatherMap: https://openweathermap.org/api
   - Census Bureau: https://api.census.gov/data/key_signup.html

2. **Install Libraries**
```bash
pip install pytrends cdcfluview census noaa-sdk pyowm
```

3. **Configure Airflow**
   - Copy `dags/data_ingestion_pipeline.py` to `$AIRFLOW_HOME/dags/`
   - Add API keys to Airflow Variables or environment

4. **Data Merging**
   - Join on timestamp + location
   - Handle missing values
   - Normalize features

## Example Usage

See `examples/data_source_integration.py` for code samples.
