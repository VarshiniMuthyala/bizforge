
import requests

BASE_URL = "http://localhost:8000"

def get_token():
    print("Getting token...")
    # Register first
    reg_data = {
        "email": "test@example.com",
        "username": "testuser",
        "password": "testpassword"
    }
    requests.post(f"{BASE_URL}/api/auth/register", json=reg_data)
    
    # Login
    data = {
        "username": "testuser",
        "password": "testpassword"
    }
    response = requests.post(f"{BASE_URL}/api/auth/login", data=data)
    if response.status_code == 200:
        return response.json()["access_token"]
    return None

def test_logo_generation(token):
    print("Testing logo generation...")
    headers = {"Authorization": f"Bearer {token}"}
    data = {
        "brand_name": "Test Brand",
        "industry": "Tech",
        "style": "modern"
    }
    response = requests.post(f"{BASE_URL}/api/generate/logo", json=data, headers=headers)
    print(f"Status: {response.status_code}")
    print(f"Response Body: {response.text}")
    return response.status_code == 200

if __name__ == "__main__":
    token = get_token()
    if token:
        test_logo_generation(token)
    else:
        print("Failed to get token. Use test_api.py first to register.")
