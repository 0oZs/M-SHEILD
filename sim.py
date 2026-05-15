import psutil
import time
from PyQt6.QtWidgets import *
from PyQt6.QtCore import *
from PyQt6.QtGui import *
import sys

class ZShieldEngine(QThread):
    update_signal = pyqtSignal(dict)

    def run(self):
        seen_pids = set(psutil.pids())
        while True:
            current_pids = set(psutil.pids())
            new_pids = current_pids - seen_pids
            
            for pid in new_pids:
                try:
                    p = psutil.Process(pid)
                    data = {
                        "name": p.name(),
                        "pid": pid,
                        "path": p.exe(),
                        "status": "ANALYZING...",
                        "risk": "LOW"
                    }
                    
                    if "temp" in data["path"].lower() or "appdata" in data["path"].lower():
                        data["risk"] = "MEDIUM"
                        data["status"] = "SUSPICIOUS LOCATION"
                    
                    self.update_signal.emit(data)
                except:
                    pass
            
            seen_pids = current_pids
            time.sleep(0.5)

class ZShieldUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("sim-SHIELD | KERNEL GUARD V1.0")
        self.setFixedSize(900, 600)
        self.setStyleSheet("background-color: #050505; color: #00FFD4; font-family: 'Consolas';")

        layout = QVBoxLayout()
        
        self.label = QLabel("🛡️ SYSTEM INTEGRITY MONITOR")
        self.label.setFont(QFont("Consolas", 18, QFont.Weight.Bold))
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.label)

        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels(["PROCESS", "PID", "RISK LEVEL", "ACTION"])
        self.table.setStyleSheet("gridline-color: #00FFD4; border: 1px solid #111;")
        self.table.horizontalHeader().setStyleSheet("QHeaderView::section { background-color: #111; color: #00FFD4; }")
        self.table.setColumnWidth(0, 200)
        self.table.setColumnWidth(2, 200)
        layout.addWidget(self.table)

        self.engine = ZShieldEngine()
        self.engine.update_signal.connect(self.add_entry)
        self.engine.start()

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

    def add_entry(self, data):
        row = self.table.rowCount()
        self.table.insertRow(row)
        self.table.setItem(row, 0, QTableWidgetItem(data["name"]))
        self.table.setItem(row, 1, QTableWidgetItem(str(data["pid"])))
        
        risk_item = QTableWidgetItem(data["risk"])
        if data["risk"] == "MEDIUM":
            risk_item.setForeground(QColor(255, 165, 0))
        self.table.setItem(row, 2, risk_item)
        
        btn = QPushButton("TERMINATE")
        btn.setStyleSheet("background-color: #220000; color: #FF0000; border: 1px solid #FF0000;")
        btn.clicked.connect(lambda: self.kill_proc(data["pid"]))
        self.table.setCellWidget(row, 3, btn)

    def kill_proc(self, pid):
        try:
            psutil.Process(pid).kill()
            print(f"[-] PID {pid} Terminated Successfully.")
        except:
            pass

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ZShieldUI()
    window.show()
    sys.exit(app.exec())