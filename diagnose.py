import requests
import sys

def check_health():
    url = "http://localhost:8000/api/health"
    try:
        response = requests.get(url)
        print(f"Health Check: {response.status_code}")
        print(response.json())
    except Exception as e:
        print(f"Health Check Failed: {e}")

def check_endpoints():
    endpoints = [
        "/",
        "/login",
        "/register",
        "/brand-generator",
        "/logo-studio",
        "/content-ai",
        "/sentiment",
        "/chat",
        "/saved",
        "/static/css/style.css",
        "/static/js/api.js"
    ]
    
    for endpoint in endpoints:
        url = f"http://localhost:8000{endpoint}"
        try:
            response = requests.get(url)
            print(f"Endpoint {endpoint}: {response.status_code}")
        except Exception as e:
            print(f"Endpoint {endpoint} Failed: {e}")

if __name__ == "__main__":
    print("--- BizForge Diagnostic ---")
    check_health()
    print("\n--- Endpoint Diagnostics ---")
    check_endpoints()
