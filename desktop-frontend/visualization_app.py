import os
from PyQt5.QtWidgets import *
from PyQt5.QtCore import QDateTime
import api
from ui_components import *

class EquipmentVisualizerApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Chemical Equipment Visualizer")
        self.setGeometry(100, 100, 1100, 900)
        
        stylesheet_path = os.path.join(os.path.dirname(__file__), 'styles.qss')
        if os.path.exists(stylesheet_path):
            with open(stylesheet_path, 'r') as f:
                self.setStyleSheet(f.read())
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        self.download_btn = create_header(main_layout, self.download_report, self.handle_logout)
        
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        
        scroll_widget = QWidget()
        scroll_layout = QVBoxLayout(scroll_widget)
        scroll_layout.setContentsMargins(32, 32, 32, 32)
        scroll_layout.setSpacing(32)
        
        self.upload_btn, self.upload_success_msg, self.stats_widget, self.stats_grid_layout, self.type_dist_list = create_upload_section(scroll_layout, self.upload_csv)
        self.viz_placeholder, self.charts_widget, self.pie_figure, self.pie_canvas, self.bar_figure, self.bar_canvas = create_visualization_section(scroll_layout)
        self.data_table = create_data_section(scroll_layout, self.load_equipment_data)
        self.history_container, self.history_layout = create_history_section(scroll_layout, self.load_history)
        
        scroll_layout.addStretch()
        scroll.setWidget(scroll_widget)
        main_layout.addWidget(scroll)
    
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
            
            self.display_stats_grid(stats)
            self.stats_widget.setVisible(True)
            self.upload_success_msg.setVisible(True)
            self.download_btn.setVisible(True)
            
            self.viz_placeholder.setVisible(False)
            self.charts_widget.setVisible(True)
            
            self.update_visualizations()
            
        except Exception as e:
            QMessageBox.critical(self, "Upload Error", str(e))
        finally:
            self.upload_btn.setEnabled(True)
            self.upload_btn.setText("Select and Upload CSV")
    
    def display_stats_grid(self, stats):
        for i in reversed(range(self.stats_grid_layout.count())):
            self.stats_grid_layout.itemAt(i).widget().deleteLater()
        
        stats_data = [
            ("Total Equipment", stats.get('total_count', 'N/A')),
            ("Avg Flowrate", f"{stats.get('avg_flowrate', 0):.2f}"),
            ("Avg Pressure", f"{stats.get('avg_pressure', 0):.2f}"),
            ("Avg Temperature", f"{stats.get('avg_temperature', 0):.2f}")
        ]
        
        for idx, (label, value) in enumerate(stats_data):
            card = QWidget()
            card.setObjectName("statCard")
            card_layout = QVBoxLayout(card)
            card_layout.setSpacing(8)
            
            label_widget = QLabel(label.upper())
            label_widget.setProperty("statLabel", True)
            card_layout.addWidget(label_widget)
            
            value_widget = QLabel(str(value))
            value_widget.setProperty("statValue", True)
            card_layout.addWidget(value_widget)
            
            self.stats_grid_layout.addWidget(card, 0, idx)
        
        self.type_dist_list.clear()
        type_dist = stats.get('type_distribution', {})
        for eq_type, count in type_dist.items():
            item = QListWidgetItem(f"{eq_type}: {count}")
            self.type_dist_list.addItem(item)
    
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
            self.data_table.setVisible(True)
            
        except Exception as e:
            QMessageBox.critical(self, "Data Load Error", str(e))
    
    def update_visualizations(self):
        try:
            data = api.fetch_equipment_data()
            
            if not data:
                QMessageBox.warning(self, "No Data", "No data available to visualize")
                return
            
            type_distribution = {}
            for equipment in data:
                eq_type = equipment.get('equipment_type', 'Unknown')
                type_distribution[eq_type] = type_distribution.get(eq_type, 0) + 1
            
            self.pie_figure.clear()
            self.pie_figure.patch.set_facecolor('#ffffff')
            ax1 = self.pie_figure.add_subplot(111)
            ax1.set_facecolor('#ffffff')
            colors = ['#60a5fa', '#f87171', '#5eead4', '#fbbf24', '#a78bfa', '#fb923c']
            
            counts = list(type_distribution.values())
            _, _, autotexts = ax1.pie(
                counts, 
                labels=type_distribution.keys(), 
                autopct=lambda pct: f'{int(round(pct * sum(counts) / 100))}',
                startangle=90, 
                colors=colors[:len(type_distribution)],
                textprops={'fontsize': 9}
            )
            for autotext in autotexts:
                autotext.set_color('white')
                autotext.set_weight('bold')
                autotext.set_fontsize(9)
            ax1.axis('equal')
            self.pie_figure.subplots_adjust(left=0.1, right=0.9, top=0.9, bottom=0.1)
            self.pie_canvas.draw_idle()
            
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
            
            self.bar_figure.clear()
            self.bar_figure.patch.set_facecolor('#ffffff')
            ax2 = self.bar_figure.add_subplot(111)
            ax2.set_facecolor('#ffffff')
            
            x = range(len(types))
            width = 0.25
            
            ax2.bar([i - width for i in x], avg_flowrate, width, label='Avg Flowrate', color='#60a5fa')
            ax2.bar(x, avg_pressure, width, label='Avg Pressure', color='#f87171')
            ax2.bar([i + width for i in x], avg_temperature, width, label='Avg Temperature', color='#5eead4')
            
            ax2.set_ylabel('Average Value', fontsize=9)
            ax2.set_xticks(x)
            ax2.set_xticklabels(types, rotation=45, ha='right', fontsize=8)
            ax2.tick_params(axis='y', labelsize=8)
            ax2.legend(fontsize=8, loc='upper left')
            ax2.grid(True, alpha=0.3, linestyle='--', linewidth=0.5)
            
            self.bar_figure.subplots_adjust(left=0.15, right=0.95, top=0.95, bottom=0.25)
            self.bar_canvas.draw_idle()
            
        except Exception as e:
            QMessageBox.critical(self, "Visualization Error", str(e))
    
    def load_history(self):
        try:
            history = api.fetch_upload_history()
            
            self.history_container.hide()
            
            for i in reversed(range(self.history_layout.count())):
                widget = self.history_layout.itemAt(i).widget()
                if widget:
                    widget.setParent(None)
                    widget.deleteLater()
            
            for idx, record in enumerate(history):
                card = create_history_card(record, len(history) - idx)
                self.history_layout.addWidget(card)
            
            self.history_container.show()
            
        except Exception as e:
            QMessageBox.critical(self, "History Load Error", str(e))
    
    def download_report(self):
        try:
            file_path, _ = QFileDialog.getSaveFileName(
                self, "Save PDF Report", 
                f"equipment_report_{QDateTime.currentDateTime().toString('yyyyMMdd_HHmmss')}.pdf", 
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
    
    def handle_logout(self):
        from login_window import LoginWindow
        self.login_window = LoginWindow()
        self.login_window.show()
        self.close()
