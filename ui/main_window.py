# ui/main_window.py

from PyQt5.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QPushButton,
    QLabel,
    QFileDialog
)

from backend.server import BackendServer, get_case_events


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("AI-Assisted DFIR Platform")
        self.setGeometry(200, 200, 600, 400)

        self.backend = BackendServer()

        self.central_widget = QWidget()
        self.layout = QVBoxLayout()

        self.status_label = QLabel("Status: Waiting for logs...")
        self.upload_button = QPushButton("Upload Logs")

        self.upload_button.clicked.connect(self.upload_logs)

        self.layout.addWidget(self.upload_button)
        self.layout.addWidget(self.status_label)

        self.central_widget.setLayout(self.layout)
        self.setCentralWidget(self.central_widget)

    def upload_logs(self):
        files, _ = QFileDialog.getOpenFileNames(
            self,
            "Select Log Files",
            "",
            "All Files (*)"
        )

        if files:
            self.backend.ingest_logs(files)
            self.status_label.setText(f"Loaded {len(files)} file(s)")
        else:
            self.status_label.setText("No files selected")

class BackendServer:

    @staticmethod
    def create_case(case_id):
        return create_case(case_id)

    @staticmethod
    def ingest_logs(case_id, file_path):
        ingest_logs(case_id, file_path)

    @staticmethod
    def get_case_events(case_id):
        return get_case_events(case_id)