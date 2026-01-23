# backend/server.py

from utils.logger import get_logger

class BackendServer:
    def __init__(self):
        self.logger = get_logger()
        self.logger.info("Backend server initialized")

    def ingest_logs(self, file_paths):
        """
        Receives log file paths from UI.
        Later this will call parsers & timeline builder.
        """
        for path in file_paths:
            self.logger.info(f"Ingesting log file: {path}")

        # Placeholder return
        return True
