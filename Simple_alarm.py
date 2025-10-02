import datetime
import time
import os

def set_alarm(alarm_time):
    print(f"⏰ Alarm set for {alarm_time} ...")

    while True:
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        if current_time == alarm_time:
            print("🔔 Wake up! Alarm ringing!")
            try:
                # For Windows (plays system beep)
                import winsound
                winsound.Beep(1000, 2000)
            except ImportError:
                # For Linux/Mac (simple print)
                print("\a")  # beep sound
            break
        time.sleep(1)

if __name__ == "__main__":
    print("=== Simple Alarm Clock ===")
    alarm_time = input("Enter alarm time in HH:MM:SS format (24-hour): ")
    set_alarm(alarm_time)
