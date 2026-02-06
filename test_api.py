
import requests

BASE_URL = "http://localhost:8000"

def test_registration():
    print("Testing registration...")
    data = {
        "email": "test@example.com",
        "username": "testuser",
        "password": "testpassword"
    }
    response = requests.post(f"{BASE_URL}/api/auth/register", json=data)
    print(f"Status: {response.status_code}")
    print(f"Response Body: {response.text}")
    try:
        print(f"Response JSON: {response.json()}")
    except:
        pass
    return response.status_code == 201

def test_login():
    print("Testing login...")
    data = {
        "username": "testuser",
        "password": "testpassword"
    }
    response = requests.post(f"{BASE_URL}/api/auth/login", data=data)
    print(f"Status: {response.status_code}")
    print(f"Response Body: {response.text}")
    try:
        print(f"Response JSON: {response.json()}")
    except:
        pass
    return response.status_code == 200

if __name__ == "__main__":
    if test_registration():
        test_login()
    else:
        # If registration failed (e.g. already exists), try login anyway
        test_login()
