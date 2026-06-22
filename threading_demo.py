import threading
import time

def process_attendance():

    for i in range(1, 6):
        print(f"Processing Attendance for Intern {i}")
        time.sleep(1)

def generate_certificate():

    for i in range(1, 6):
        print(f"Generating Certificate for Intern {i}")
        time.sleep(1)

attendance_thread = threading.Thread(
    target=process_attendance
)

certificate_thread = threading.Thread(
    target=generate_certificate
)

attendance_thread.start()
certificate_thread.start()
attendance_thread.join()
certificate_thread.join()

print("\nAll tasks completed.")