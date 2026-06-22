import multiprocessing
import time


def generate_report(intern_name):
    print(f"Generating report for {intern_name}...")
    time.sleep(2)
    print(f"Report generated for {intern_name}")

if __name__ == "__main__":
    process1 = multiprocessing.Process(
        target=generate_report,
        args=("Nidhi",)
    )

    process2 = multiprocessing.Process(
        target=generate_report,
        args=("Khushi",)
    )

    process3 = multiprocessing.Process(
        target=generate_report,
        args=("Raushan",)
    )

    process1.start()
    process2.start()
    process3.start()

    process1.join()
    process2.join()
    process3.join()

    print("\nAll reports generated successfully.")