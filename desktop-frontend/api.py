import requests

BASE_URL = "http://localhost:8000/api"

def fetch_equipment_data():
    """Fetch all equipment data from the API"""
    try:
        response = requests.get(f"{BASE_URL}/data/")
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise Exception(f"Failed to fetch data: {str(e)}")

def upload_csv(file_path):
    """Upload a CSV file to the API"""
    try:
        with open(file_path, 'rb') as f:
            files = {'file': f}
            response = requests.post(f"{BASE_URL}/upload/", files=files)
            response.raise_for_status()
            return response.json()
    except requests.exceptions.RequestException as e:
        raise Exception(f"Failed to upload CSV: {str(e)}")
    except FileNotFoundError:
        raise Exception("File not found")

def fetch_upload_history():
    """Fetch the last 5 upload history records"""
    try:
        response = requests.get(f"{BASE_URL}/history/")
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise Exception(f"Failed to fetch history: {str(e)}")
