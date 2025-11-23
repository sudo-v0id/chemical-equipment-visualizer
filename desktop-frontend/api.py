import requests

BASE_URL = "http://localhost:8000/api"
auth_token = None

def login(username, password):
    global auth_token
    response = requests.post(f"{BASE_URL}/login/", 
                            json={'username': username, 'password': password})
    response.raise_for_status()
    data = response.json()
    auth_token = data.get('token')
    return auth_token

def get_headers():
    if auth_token:
        return {'Authorization': f'Token {auth_token}'}
    return {}

def fetch_equipment_data():
    response = requests.get(f"{BASE_URL}/data/", headers=get_headers())
    response.raise_for_status()
    return response.json()

def upload_csv(file_path):
    with open(file_path, 'rb') as f:
        files = {'file': f}
        response = requests.post(f"{BASE_URL}/upload/", files=files, headers=get_headers())
        response.raise_for_status()
        return response.json()

def fetch_upload_history():
    response = requests.get(f"{BASE_URL}/history/", headers=get_headers())
    response.raise_for_status()
    return response.json()

def download_report():
    response = requests.get(f"{BASE_URL}/generate-report/", headers=get_headers())
    response.raise_for_status()
    return response.content
