"""
Task scheduler setup.
"""
from app.core.logging import logger

class Scheduler:
    def __init__(self):
        self.is_running = False

    def start(self):
        self.is_running = True
        logger.info("Scheduler started successfully.")

    def stop(self):
        self.is_running = False
        logger.info("Scheduler stopped.")

scheduler = Scheduler()
