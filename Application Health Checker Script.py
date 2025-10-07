import requests

APP_URL = "https://example.com"

try:
    response = requests.get(APP_URL, timeout=5)
    
    if 200 <= response.status_code < 300:
        print("Application is UP and running")
    else:
        print("Application is DOWN. Status code:", response.status_code)

except requests.exceptions.RequestException as e:
    print("Could not reach the application. Error:", e)
