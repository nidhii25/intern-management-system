import logging

logging.basicConfig(
    filename="tesreco.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def log_login():
    logging.info("User logged in successfully.")

def log_error(message):
    logging.error(message)

def log_report():
    logging.info("Performance report generated successfully.")