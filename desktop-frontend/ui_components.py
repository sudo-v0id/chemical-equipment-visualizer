from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import matplotlib
matplotlib.use('Qt5Agg')

def create_header(parent, download_callback, logout_callback):
    header = QWidget()
    header.setObjectName("appHeader")
    header_layout = QHBoxLayout(header)
    header_layout.setContentsMargins(24, 24, 24, 24)
    
    title = QLabel("Chemical Equipment Visualizer")
    title.setProperty("heading", True)
    header_layout.addWidget(title)
    
    header_layout.addStretch()
    
    download_btn = QPushButton("Download PDF Report")
    download_btn.setObjectName("primaryButton")
    download_btn.clicked.connect(download_callback)
    download_btn.setVisible(False)
    header_layout.addWidget(download_btn)
    
    logout_btn = QPushButton("Logout")
    logout_btn.setObjectName("secondaryButton")
    logout_btn.clicked.connect(logout_callback)
    header_layout.addWidget(logout_btn)
    
    parent.addWidget(header)
    return download_btn

def create_upload_section(parent, upload_callback):
    section = QWidget()
    section.setObjectName("section")
    layout = QVBoxLayout(section)
    layout.setContentsMargins(32, 32, 32, 32)
    layout.setSpacing(24)
    
    title = QLabel("Upload CSV File")
    title.setProperty("sectionHeader", True)
    layout.addWidget(title)
    
    controls_layout = QHBoxLayout()
    controls_layout.setSpacing(16)
    
    upload_btn = QPushButton("Select and Upload CSV")
    upload_btn.setObjectName("primaryButton")
    upload_btn.clicked.connect(upload_callback)
    controls_layout.addWidget(upload_btn)
    controls_layout.addStretch()
    
    layout.addLayout(controls_layout)
    
    upload_success_msg = QLabel("Upload successful!")
    upload_success_msg.setProperty("success", True)
    upload_success_msg.setVisible(False)
    layout.addWidget(upload_success_msg)
    
    stats_widget = QWidget()
    stats_widget.setVisible(False)
    stats_layout = QVBoxLayout(stats_widget)
    stats_layout.setContentsMargins(0, 24, 0, 0)
    stats_layout.setSpacing(16)
    
    summary_title = QLabel("Upload Summary")
    summary_title.setProperty("subSectionHeader", True)
    stats_layout.addWidget(summary_title)
    
    stats_grid = QWidget()
    stats_grid.setObjectName("statsGrid")
    stats_grid_layout = QGridLayout(stats_grid)
    stats_grid_layout.setContentsMargins(1, 1, 1, 1)
    stats_grid_layout.setSpacing(0)
    stats_layout.addWidget(stats_grid)
    
    type_dist_widget = QWidget()
    type_dist_layout = QVBoxLayout(type_dist_widget)
    type_dist_layout.setContentsMargins(0, 24, 0, 0)
    type_dist_layout.setSpacing(16)
    
    dist_title = QLabel("Equipment Types")
    dist_title.setProperty("smallHeader", True)
    type_dist_layout.addWidget(dist_title)
    
    type_dist_list = QListWidget()
    type_dist_list.setObjectName("typeDistList")
    type_dist_list.setMinimumHeight(250)
    type_dist_list.setSelectionMode(QAbstractItemView.NoSelection)
    type_dist_layout.addWidget(type_dist_list)
    
    stats_layout.addWidget(type_dist_widget)
    layout.addWidget(stats_widget)
    
    parent.addWidget(section)
    return upload_btn, upload_success_msg, stats_widget, stats_grid_layout, type_dist_list

def create_visualization_section(parent):
    section = QWidget()
    section.setObjectName("section")
    layout = QVBoxLayout(section)
    layout.setContentsMargins(32, 32, 32, 32)
    layout.setSpacing(24)
    
    title = QLabel("Data Visualizations")
    title.setProperty("sectionHeader", True)
    layout.addWidget(title)
    
    viz_placeholder = QLabel("Upload a CSV file to see visualizations")
    viz_placeholder.setProperty("placeholder", True)
    layout.addWidget(viz_placeholder)
    
    charts_widget = QWidget()
    charts_widget.setVisible(False)
    charts_layout = QGridLayout(charts_widget)
    charts_layout.setSpacing(32)
    
    pie_container = QWidget()
    pie_container.setObjectName("chartBox")
    pie_layout = QVBoxLayout(pie_container)
    pie_layout.setContentsMargins(32, 32, 32, 32)
    pie_layout.setSpacing(16)
    
    pie_title = QLabel("EQUIPMENT TYPE DISTRIBUTION")
    pie_title.setProperty("chartTitle", True)
    pie_layout.addWidget(pie_title)
    
    pie_figure = Figure(figsize=(4, 3.5), dpi=90, facecolor='#ffffff')
    pie_canvas = FigureCanvas(pie_figure)
    pie_canvas.setStyleSheet("background-color: #ffffff;")
    pie_canvas.setMinimumSize(360, 280)
    pie_canvas.setMaximumSize(500, 350)
    pie_layout.addWidget(pie_canvas)
    
    charts_layout.addWidget(pie_container, 0, 0)
    
    bar_container = QWidget()
    bar_container.setObjectName("chartBox")
    bar_layout = QVBoxLayout(bar_container)
    bar_layout.setContentsMargins(32, 32, 32, 32)
    bar_layout.setSpacing(16)
    
    bar_title = QLabel("AVERAGE METRICS BY TYPE")
    bar_title.setProperty("chartTitle", True)
    bar_layout.addWidget(bar_title)
    
    bar_figure = Figure(figsize=(4, 3.5), dpi=90, facecolor='#ffffff')
    bar_canvas = FigureCanvas(bar_figure)
    bar_canvas.setStyleSheet("background-color: #ffffff;")
    bar_canvas.setMinimumSize(360, 280)
    bar_canvas.setMaximumSize(500, 350)
    bar_layout.addWidget(bar_canvas)
    
    charts_layout.addWidget(bar_container, 0, 1)
    
    layout.addWidget(charts_widget)
    
    parent.addWidget(section)
    return viz_placeholder, charts_widget, pie_figure, pie_canvas, bar_figure, bar_canvas

def create_data_section(parent, load_callback):
    section = QWidget()
    section.setObjectName("section")
    layout = QVBoxLayout(section)
    layout.setContentsMargins(32, 32, 32, 32)
    layout.setSpacing(24)
    
    header_layout = QHBoxLayout()
    title = QLabel("Equipment Data")
    title.setProperty("sectionHeader", True)
    header_layout.addWidget(title)
    header_layout.addStretch()
    
    load_btn = QPushButton("Load Data")
    load_btn.setObjectName("secondaryButton")
    load_btn.clicked.connect(load_callback)
    header_layout.addWidget(load_btn)
    
    layout.addLayout(header_layout)
    
    data_table = QTableWidget()
    data_table.setObjectName("dataTable")
    data_table.setColumnCount(6)
    data_table.setHorizontalHeaderLabels([
        "ID", "Equipment Name", "Type", "Flowrate", "Pressure", "Temperature"
    ])
    
    data_table.setColumnHidden(0, True)
    data_table.verticalHeader().setVisible(False)
    data_table.verticalHeader().setDefaultSectionSize(48)
    
    header = data_table.horizontalHeader()
    header.setSectionResizeMode(1, QHeaderView.Stretch)
    header.setSectionResizeMode(2, QHeaderView.Interactive)
    header.setSectionResizeMode(3, QHeaderView.Interactive)
    header.setSectionResizeMode(4, QHeaderView.Interactive)
    header.setSectionResizeMode(5, QHeaderView.Interactive)
    header.setStretchLastSection(False)
    
    data_table.setShowGrid(False)
    data_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
    data_table.setVerticalScrollMode(QAbstractItemView.ScrollPerPixel)
    data_table.setMinimumHeight(400)
    data_table.setVisible(False)
    layout.addWidget(data_table)
    
    parent.addWidget(section)
    return data_table

def create_history_section(parent, load_callback):
    section = QWidget()
    section.setObjectName("section")
    layout = QVBoxLayout(section)
    layout.setContentsMargins(32, 32, 32, 32)
    layout.setSpacing(24)
    
    header_layout = QHBoxLayout()
    title = QLabel("Upload History")
    title.setProperty("sectionHeader", True)
    header_layout.addWidget(title)
    header_layout.addStretch()
    
    load_btn = QPushButton("View Upload History")
    load_btn.setObjectName("secondaryButton")
    load_btn.clicked.connect(load_callback)
    header_layout.addWidget(load_btn)
    
    layout.addLayout(header_layout)
    
    history_container = QWidget()
    history_layout = QVBoxLayout(history_container)
    history_layout.setSpacing(24)
    layout.addWidget(history_container)
    
    parent.addWidget(section)
    return history_container, history_layout

def create_history_card(record, upload_number):
    card = QWidget()
    card.setObjectName("historyCard")
    layout = QVBoxLayout(card)
    layout.setContentsMargins(32, 32, 32, 32)
    layout.setSpacing(16)
    
    card_title = QLabel(f"UPLOAD #{upload_number}")
    card_title.setProperty("cardTitle", True)
    layout.addWidget(card_title)
    
    info_grid = QWidget()
    info_layout = QGridLayout(info_grid)
    info_layout.setSpacing(16)
    
    info_data = [
        ("DATE", record.get('upload_date', 'N/A')),
        ("TOTAL EQUIPMENT", str(record.get('total_count', 'N/A'))),
        ("AVG FLOWRATE", f"{record.get('avg_flowrate', 0):.2f}"),
        ("AVG PRESSURE", f"{record.get('avg_pressure', 0):.2f}"),
        ("AVG TEMPERATURE", f"{record.get('avg_temperature', 0):.2f}")
    ]
    
    for idx, (label, value) in enumerate(info_data):
        col = idx % 3
        row = idx // 3
        
        info_widget = QWidget()
        info_widget_layout = QVBoxLayout(info_widget)
        info_widget_layout.setSpacing(4)
        
        label_widget = QLabel(label)
        label_widget.setProperty("infoLabel", True)
        info_widget_layout.addWidget(label_widget)
        
        value_widget = QLabel(value)
        value_widget.setProperty("infoValue", True)
        info_widget_layout.addWidget(value_widget)
        
        info_layout.addWidget(info_widget, row, col)
    
    layout.addWidget(info_grid)
    
    type_dist = record.get('type_distribution', {})
    if type_dist:
        dist_title = QLabel("TYPE DISTRIBUTION")
        dist_title.setProperty("smallHeader", True)
        layout.addWidget(dist_title)
        
        dist_grid = QWidget()
        dist_layout = QGridLayout(dist_grid)
        dist_layout.setSpacing(8)
        
        for idx, (eq_type, count) in enumerate(type_dist.items()):
            col = idx % 3
            row = idx // 3
            
            item = QLabel(f"{eq_type}: {count}")
            item.setObjectName("typeDistItem")
            dist_layout.addWidget(item, row, col)
        
        layout.addWidget(dist_grid)
    
    return card
