import os
from PyQt5.QtWidgets import *
from PyQt5.QtCore import Qt
import api

class LoginWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Chemical Equipment Visualizer - Login")
        self.setGeometry(100, 100, 500, 600)
        
        stylesheet_path = os.path.join(os.path.dirname(__file__), 'styles.qss')
        if os.path.exists(stylesheet_path):
            with open(stylesheet_path, 'r') as f:
                self.setStyleSheet(f.read())
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        central_widget.setObjectName("loginBackground")
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        center_container = QWidget()
        center_layout = QVBoxLayout(center_container)
        center_layout.setAlignment(Qt.AlignCenter)
        
        login_card = QWidget()
        login_card.setObjectName("loginCard")
        login_card.setFixedWidth(400)
        card_layout = QVBoxLayout(login_card)
        card_layout.setContentsMargins(48, 48, 48, 48)
        card_layout.setSpacing(24)
        
        title = QLabel("Login")
        title.setProperty("loginTitle", True)
        title.setAlignment(Qt.AlignCenter)
        card_layout.addWidget(title)
        
        username_label = QLabel("USERNAME:")
        username_label.setProperty("subheading", True)
        card_layout.addWidget(username_label)
        
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Username")
        card_layout.addWidget(self.username_input)
        
        password_label = QLabel("PASSWORD:")
        password_label.setProperty("subheading", True)
        card_layout.addWidget(password_label)
        
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.returnPressed.connect(self.handle_login)
        card_layout.addWidget(self.password_input)
        
        self.error_label = QLabel("")
        self.error_label.setProperty("error", True)
        self.error_label.setVisible(False)
        card_layout.addWidget(self.error_label)
        
        self.login_btn = QPushButton("Login")
        self.login_btn.setObjectName("primaryButton")
        self.login_btn.setMinimumHeight(48)
        self.login_btn.clicked.connect(self.handle_login)
        card_layout.addWidget(self.login_btn)
        
        center_layout.addWidget(login_card)
        main_layout.addWidget(center_container)
    
    def handle_login(self):
        username = self.username_input.text()
        password = self.password_input.text()
        
        if not username or not password:
            self.error_label.setText("Please enter username and password")
            self.error_label.setVisible(True)
            return
        
        try:
            self.login_btn.setEnabled(False)
            self.login_btn.setText("Logging in...")
            
            token = api.login(username, password)
            
            from visualization_app import EquipmentVisualizerApp
            self.main_window = EquipmentVisualizerApp()
            self.main_window.show()
            self.close()
        except Exception:
            self.error_label.setText("Invalid credentials")
            self.error_label.setVisible(True)
            self.login_btn.setEnabled(True)
            self.login_btn.setText("Login")
