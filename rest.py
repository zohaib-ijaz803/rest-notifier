from plyer import notification
import time

if __name__ == "__main__":
    while True:
        notification.notify(
            title ="*** Take Rest ***",
            message = "Rest is vital for better health. Take a break and relax your mind and body.",
           app_icon="take_rest.ico",
           timeout=5)
        time.sleep(20)
     