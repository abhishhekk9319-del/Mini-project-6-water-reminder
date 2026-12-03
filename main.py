import time
from plyer import notification

def send_notification():
    while True:
        notification.notify(
            title="water Reminder for Abhishek",
            message="Time to drink water!",
            timeout=10
        )
        time.sleep(3)

send_notification()

