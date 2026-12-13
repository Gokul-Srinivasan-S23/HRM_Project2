import logging
import os


# Create a logger that saves test logs inside reports/automation.log
def get_logger(name):
    report_dir = "reports"
    if not os.path.exists(report_dir):
        os.makedirs(report_dir)

    logger = logging.getLogger(name)
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)
    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(name)s - %(message)s")

    file_handler = logging.FileHandler(os.path.join(report_dir, "automation.log"))
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger
