import requests

BASE_URL = "http://localhost:8000/api"
auth_token = None

def login(username, password):
    """Login and store token"""
    global auth_token
    try:
        response = requests.post(f"{BASE_URL}/login/", 
                                json={'username': username, 'password': password})
        response.raise_for_status()
        data = response.json()
        auth_token = data.get('token')
        return auth_token
    except requests.exceptions.RequestException as e:
        raise Exception(f"Login failed: {str(e)}")

def get_headers():
    """Get headers with authentication token"""
    if auth_token:
        return {'Authorization': f'Token {auth_token}'}
    return {}

def fetch_equipment_data():
    """Fetch all equipment data from the API"""
    try:
        response = requests.get(f"{BASE_URL}/data/", headers=get_headers())
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise Exception(f"Failed to fetch data: {str(e)}")

def upload_csv(file_path):
    """Upload a CSV file to the API"""
    try:
        with open(file_path, 'rb') as f:
            files = {'file': f}
            response = requests.post(f"{BASE_URL}/upload/", files=files, headers=get_headers())
            response.raise_for_status()
            return response.json()
    except requests.exceptions.RequestException as e:
        raise Exception(f"Failed to upload CSV: {str(e)}")
    except FileNotFoundError:
        raise Exception("File not found")

def fetch_upload_history():
    """Fetch the last 5 upload history records"""
    try:
        response = requests.get(f"{BASE_URL}/history/", headers=get_headers())
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise Exception(f"Failed to fetch history: {str(e)}")

def download_report():
    """Download PDF report"""
    try:
        response = requests.get(f"{BASE_URL}/generate-report/", headers=get_headers())
        response.raise_for_status()
        return response.content
    except requests.exceptions.RequestException as e:
        raise Exception(f"Failed to download report: {str(e)}")
