import requests

def send_sms(phone, message):
    api_url = "https://api.textbee.dev/api/v1/gateway/devices/69f09ba6b5cd3ce4c7576779/send-sms"
    api_key = "14113455-d162-4396-a093-689a307f4386"
    
    clean_phone = str(phone).strip()
    if clean_phone.startswith('0'):
        clean_phone = '+260' + clean_phone[1:]
    elif not clean_phone.startswith('+'):
        clean_phone = '+' + clean_phone
    
    payload = {
        "recipients": [clean_phone],
        "message": message
    }
    
    headers = {
        "x-api-key": api_key
    }

    try:
        response = requests.post(api_url, json=payload, headers=headers)
        print(f"TextBee Response: {response.status_code} - {response.text}")
        return response.json()
    except Exception as e:
        print(f"SMS Error: {e}")
        return None