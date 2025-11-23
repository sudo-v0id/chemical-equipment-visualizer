import sys
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt, QDateTime
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import api

class LoginDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Login")
        self.setFixedSize(300, 150)
        
        layout = QVBoxLayout()
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Username")
        layout.addWidget(QLabel("Username:"))
        layout.addWidget(self.username_input)
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(QLineEdit.Password)
        layout.addWidget(QLabel("Password:"))
        layout.addWidget(self.password_input)
        
        self.error_label = QLabel("")
        self.error_label.setStyleSheet("color: red;")
        layout.addWidget(self.error_label)
        
        self.login_btn = QPushButton("Login")
        self.login_btn.clicked.connect(self.handle_login)
        layout.addWidget(self.login_btn)
        
        self.setLayout(layout)
    
    def handle_login(self):
        username = self.username_input.text()
        password = self.password_input.text()
        
        if not username or not password:
            self.error_label.setText("Please enter username and password")
            return
        
        try:
            self.login_btn.setEnabled(False)
            self.login_btn.setText("Logging in...")
            
            token = api.login(username, password)
            
            if token:
                self.accept()
            else:
                self.error_label.setText("Login failed")
                self.login_btn.setEnabled(True)
                self.login_btn.setText("Login")
        except Exception as e:
            self.error_label.setText(str(e))
            self.login_btn.setEnabled(True)
            self.login_btn.setText("Login")

class EquipmentVisualizerApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Chemical Equipment Parameter Visualizer")
        self.setGeometry(100, 100, 1200, 800)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        # Add download button at top (initially hidden)
        header_layout = QHBoxLayout()
        self.download_btn = QPushButton("Download PDF Report")
        self.download_btn.clicked.connect(self.download_report)
        self.download_btn.setVisible(False)  # Hidden until CSV upload
        header_layout.addWidget(self.download_btn)
        header_layout.addStretch()
        main_layout.addLayout(header_layout)
        
        self.tabs = QTabWidget()
        main_layout.addWidget(self.tabs)
        
        # Setup all the tabs
        self.create_upload_tab()
        self.create_data_tab()
        self.create_visualization_tab()
        self.create_history_tab()
        
    def create_upload_tab(self):
        upload_widget = QWidget()
        layout = QVBoxLayout(upload_widget)
        
        title = QLabel("Upload CSV File")
        title.setStyleSheet("font-size: 18px; font-weight: bold;")
        layout.addWidget(title)
        
        self.upload_btn = QPushButton("Select and Upload CSV")
        self.upload_btn.clicked.connect(self.upload_csv)
        layout.addWidget(self.upload_btn)
        
        # Stats display
        self.stats_display = QTextEdit()
        self.stats_display.setReadOnly(True)
        self.stats_display.setMaximumHeight(300)
        layout.addWidget(QLabel("Upload Summary:"))
        layout.addWidget(self.stats_display)
        
        layout.addStretch()
        self.tabs.addTab(upload_widget, "Upload CSV")
        
    def create_data_tab(self):
        data_widget = QWidget()
        layout = QVBoxLayout(data_widget)
        
        # Title and refresh button
        header_layout = QHBoxLayout()
        title = QLabel("Equipment Data Table")
        title.setStyleSheet("font-size: 18px; font-weight: bold;")
        header_layout.addWidget(title)
        header_layout.addStretch()
        
        refresh_btn = QPushButton("Refresh Data")
        refresh_btn.clicked.connect(self.load_equipment_data)
        header_layout.addWidget(refresh_btn)
        layout.addLayout(header_layout)
        
        # Data table
        self.data_table = QTableWidget()
        self.data_table.setColumnCount(6)
        self.data_table.setHorizontalHeaderLabels([
            "ID", "Equipment Name", "Type", "Flowrate", "Pressure", "Temperature"
        ])
        layout.addWidget(self.data_table)
        
        self.tabs.addTab(data_widget, "Data Table")
        
    def create_visualization_tab(self):
        viz_widget = QWidget()
        layout = QVBoxLayout(viz_widget)
        
        title = QLabel("Data Visualizations")
        title.setStyleSheet("font-size: 18px; font-weight: bold;")
        layout.addWidget(title)
        
        # Pie chart
        self.pie_figure = Figure(figsize=(8, 4))
        self.pie_canvas = FigureCanvas(self.pie_figure)
        layout.addWidget(QLabel("Equipment Type Distribution:"))
        layout.addWidget(self.pie_canvas)
        
        # Bar chart
        self.bar_figure = Figure(figsize=(8, 4))
        self.bar_canvas = FigureCanvas(self.bar_figure)
        layout.addWidget(QLabel("Average Metrics by Equipment Type:"))
        layout.addWidget(self.bar_canvas)
        
        refresh_viz_btn = QPushButton("Refresh Visualizations")
        refresh_viz_btn.clicked.connect(self.update_visualizations)
        layout.addWidget(refresh_viz_btn)
        
        self.tabs.addTab(viz_widget, "Visualizations")
        
    def create_history_tab(self):
        history_widget = QWidget()
        layout = QVBoxLayout(history_widget)
        
        header_layout = QHBoxLayout()
        title = QLabel("Upload History (Last 5)")
        title.setStyleSheet("font-size: 18px; font-weight: bold;")
        header_layout.addWidget(title)
        header_layout.addStretch()
        
        refresh_history_btn = QPushButton("Refresh History")
        refresh_history_btn.clicked.connect(self.load_history)
        header_layout.addWidget(refresh_history_btn)
        layout.addLayout(header_layout)
        
        self.history_display = QTextEdit()
        self.history_display.setReadOnly(True)
        layout.addWidget(self.history_display)
        
        self.tabs.addTab(history_widget, "Upload History")
        
    def upload_csv(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select CSV File", "", "CSV Files (*.csv)"
        )
        
        if not file_path:
            return
        
        try:
            self.upload_btn.setEnabled(False)
            self.upload_btn.setText("Uploading...")
            
            response = api.upload_csv(file_path)
            
            stats = response.get('stats', {})
            stats_text = f"""Upload Successful!

Total Equipment Count: {stats.get('total_count', 'N/A')}
Average Flowrate: {stats.get('avg_flowrate', 0):.2f}
Average Pressure: {stats.get('avg_pressure', 0):.2f}
Average Temperature: {stats.get('avg_temperature', 0):.2f}

Equipment Type Distribution:
"""
            type_dist = stats.get('type_distribution', {})
            for eq_type, count in type_dist.items():
                stats_text += f"  {eq_type}: {count}\n"
            
            self.stats_display.setText(stats_text)
            
            # Show download button after successful upload
            self.download_btn.setVisible(True)
            
            # Refresh everything
            self.load_equipment_data()
            self.update_visualizations()
            self.load_history()
            
            QMessageBox.information(self, "Success", "CSV uploaded successfully!")
            
        except Exception as e:
            QMessageBox.critical(self, "Upload Error", str(e))
        finally:
            self.upload_btn.setEnabled(True)
            self.upload_btn.setText("Select and Upload CSV")
    
    def load_equipment_data(self):
        try:
            data = api.fetch_equipment_data()
            
            self.data_table.setRowCount(len(data))
            
            for row_idx, equipment in enumerate(data):
                self.data_table.setItem(row_idx, 0, QTableWidgetItem(str(equipment.get('id', ''))))
                self.data_table.setItem(row_idx, 1, QTableWidgetItem(equipment.get('equipment_name', '')))
                self.data_table.setItem(row_idx, 2, QTableWidgetItem(equipment.get('equipment_type', '')))
                self.data_table.setItem(row_idx, 3, QTableWidgetItem(str(equipment.get('flowrate', ''))))
                self.data_table.setItem(row_idx, 4, QTableWidgetItem(str(equipment.get('pressure', ''))))
                self.data_table.setItem(row_idx, 5, QTableWidgetItem(str(equipment.get('temperature', ''))))
            
            self.data_table.resizeColumnsToContents()
            
        except Exception as e:
            QMessageBox.critical(self, "Data Load Error", str(e))
    
    def update_visualizations(self):
        try:
            data = api.fetch_equipment_data()
            
            if not data:
                QMessageBox.warning(self, "No Data", "No data available to visualize")
                return
            
            # Calculate type distribution for pie chart
            type_distribution = {}
            for equipment in data:
                eq_type = equipment.get('equipment_type', 'Unknown')
                type_distribution[eq_type] = type_distribution.get(eq_type, 0) + 1
            
            # Draw pie chart
            self.pie_figure.clear()
            ax1 = self.pie_figure.add_subplot(111)
            ax1.pie(type_distribution.values(), labels=type_distribution.keys(), 
                   autopct='%1.1f%%', startangle=90)
            ax1.set_title('Equipment Type Distribution')
            self.pie_canvas.draw()
            
            # Calculate averages by type for bar chart
            metrics = {}
            for equipment in data:
                eq_type = equipment.get('equipment_type', 'Unknown')
                if eq_type not in metrics:
                    metrics[eq_type] = {'flowrate': [], 'pressure': [], 'temperature': []}
                
                metrics[eq_type]['flowrate'].append(equipment.get('flowrate', 0))
                metrics[eq_type]['pressure'].append(equipment.get('pressure', 0))
                metrics[eq_type]['temperature'].append(equipment.get('temperature', 0))
            
            types = list(metrics.keys())
            avg_flowrate = [sum(metrics[t]['flowrate'])/len(metrics[t]['flowrate']) for t in types]
            avg_pressure = [sum(metrics[t]['pressure'])/len(metrics[t]['pressure']) for t in types]
            avg_temperature = [sum(metrics[t]['temperature'])/len(metrics[t]['temperature']) for t in types]
            
            # Draw bar chart
            self.bar_figure.clear()
            ax2 = self.bar_figure.add_subplot(111)
            
            x = range(len(types))
            width = 0.25
            
            ax2.bar([i - width for i in x], avg_flowrate, width, label='Avg Flowrate', color='skyblue')
            ax2.bar(x, avg_pressure, width, label='Avg Pressure', color='salmon')
            ax2.bar([i + width for i in x], avg_temperature, width, label='Avg Temperature', color='lightgreen')
            
            ax2.set_xlabel('Equipment Type')
            ax2.set_ylabel('Average Value')
            ax2.set_title('Average Metrics by Equipment Type')
            ax2.set_xticks(x)
            ax2.set_xticklabels(types, rotation=45, ha='right')
            ax2.legend()
            
            self.bar_figure.tight_layout()
            self.bar_canvas.draw()
            
        except Exception as e:
            QMessageBox.critical(self, "Visualization Error", str(e))
    
    def load_history(self):
        try:
            history = api.fetch_upload_history()
            
            history_text = ""
            for idx, record in enumerate(history):
                history_text += f"=== Upload #{len(history) - idx} ===\n"
                history_text += f"Date: {record.get('upload_date', 'N/A')}\n"
                history_text += f"Total Equipment: {record.get('total_count', 'N/A')}\n"
                history_text += f"Avg Flowrate: {record.get('avg_flowrate', 0):.2f}\n"
                history_text += f"Avg Pressure: {record.get('avg_pressure', 0):.2f}\n"
                history_text += f"Avg Temperature: {record.get('avg_temperature', 0):.2f}\n"
                history_text += "\nType Distribution:\n"
                
                type_dist = record.get('type_distribution', {})
                for eq_type, count in type_dist.items():
                    history_text += f"  {eq_type}: {count}\n"
                
                history_text += "\n"
            
            self.history_display.setText(history_text)
            
        except Exception as e:
            QMessageBox.critical(self, "History Load Error", str(e))
    
    def download_report(self):
        try:
            file_path, _ = QFileDialog.getSaveFileName(
                self, "Save PDF Report", f"equipment_report_{QDateTime.currentDateTime().toString('yyyyMMdd_HHmmss')}.pdf", 
                "PDF Files (*.pdf)"
            )
            
            if not file_path:
                return
            
            pdf_data = api.download_report()
            
            with open(file_path, 'wb') as f:
                f.write(pdf_data)
            
            QMessageBox.information(self, "Success", "Report downloaded successfully!")
            
        except Exception as e:
            QMessageBox.critical(self, "Download Error", str(e))

def main():
    app = QApplication(sys.argv)
    
    # Show login dialog first
    login = LoginDialog()
    if login.exec_() == QDialog.Accepted:
        # Login successful, show main window
        window = EquipmentVisualizerApp()
        window.show()
        sys.exit(app.exec_())
    else:
        # Login cancelled or failed
        sys.exit()

if __name__ == "__main__":
    main()
