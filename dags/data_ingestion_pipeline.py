from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import pandas as pd
import requests
from pytrends.request import TrendReq

def fetch_cdc_data(**context):
    """Fetch CDC FluView data"""
    url = 'https://gis.cdc.gov/grasp/fluview/FluViewPhase2CustomDownload.ashx'
    params = {'AppVersion': '1', 'DatasourceDT': '1', 'RegionTypeId': '3'}
    response = requests.get(url, params=params)
    df = pd.read_csv(pd.io.common.StringIO(response.text))
    df.to_csv('/data/cdc_flu.csv', index=False)
    return True

def fetch_weather_data(**context):
    """Fetch weather forecasts from OpenWeatherMap"""
    api_key = 'YOUR_API_KEY'
    cities = ['New York', 'Los Angeles', 'Chicago']
    weather_data = []
    
    for city in cities:
        url = f'http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}'
        response = requests.get(url).json()
        weather_data.append(response)
    
    df = pd.DataFrame(weather_data)
    df.to_csv('/data/weather.csv', index=False)
    return True

def fetch_google_trends(**context):
    """Fetch Google Trends data for health symptoms"""
    pytrends = TrendReq(hl='en-US', tz=360)
    keywords = ['flu symptoms', 'covid symptoms', 'emergency room']
    pytrends.build_payload(keywords, timeframe='today 3-m')
    trends = pytrends.interest_over_time()
    trends.to_csv('/data/google_trends.csv')
    return True

def merge_data_sources(**context):
    """Merge all data sources on date and location"""
    cdc = pd.read_csv('/data/cdc_flu.csv')
    weather = pd.read_csv('/data/weather.csv')
    trends = pd.read_csv('/data/google_trends.csv')
    
    merged = cdc.merge(weather, on=['date', 'location'], how='left')
    merged = merged.merge(trends, on='date', how='left')
    
    merged.to_csv('/data/merged_features.csv', index=False)
    return True

default_args = {
    'owner': 'ml-ops',
    'start_date': datetime(2024, 1, 1),
    'retries': 2,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'data_ingestion_pipeline',
    default_args=default_args,
    description='Daily data ingestion from CDC, weather, and Google Trends',
    schedule_interval='0 2 * * *',
    catchup=False,
    tags=['data', 'ingestion'],
) as dag:
    
    cdc_task = PythonOperator(task_id='fetch_cdc', python_callable=fetch_cdc_data)
    weather_task = PythonOperator(task_id='fetch_weather', python_callable=fetch_weather_data)
    trends_task = PythonOperator(task_id='fetch_trends', python_callable=fetch_google_trends)
    merge_task = PythonOperator(task_id='merge_data', python_callable=merge_data_sources)
    
    [cdc_task, weather_task, trends_task] >> merge_task
