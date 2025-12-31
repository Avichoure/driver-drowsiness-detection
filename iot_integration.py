# Driver Drowsiness Detection - IoT Integration
# Author: Avishkar Choure
# Part 2: IoT Alert System Integration

import requests
import time

# Replace with your ESP8266 IP Address
ESP8266_IP_ADDRESS = "http://192.168.1.100"

def send_iot_alert():
    """
    Send HTTP request to ESP8266 to trigger buzzer and LED alert
    """
    try:
        alert_url = f"{ESP8266_IP_ADDRESS}/alert"
        response = requests.get(alert_url, timeout=2)
        if response.status_code == 200:
            print("IoT Alert sent successfully!")
            return True
        else:
            print("IoT device responded with error")
            return False
    except requests.exceptions.RequestException as e:
        print(f"IoT device not connected: {e}")
        return False

def continuous_alert():
    """
    Send continuous alerts until drowsiness is detected
    """
    while True:
        send_iot_alert()
        time.sleep(1)

# Example integration with drowsiness detection
# Add this to your drowsiness_detection.py:

"""
if COUNTER >= DROWSY_TIME:
    cv2.putText(frame, "DROWSINESS ALERT!", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)
    send_iot_alert()  # Add this line
"""

# Data Flow:
# Camera -> Python Detection -> HTTP Request -> ESP8266 -> Buzzer + LED

if __name__ == "__main__":
    # Test the IoT alert
    print("Testing IoT Alert System...")
    send_iot_alert()

