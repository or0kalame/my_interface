"""
Окно входа в систему
"""
from PyQt6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QMessageBox, QFrame)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QIcon, QPalette, QColor


class LoginWindow(QDialog):
    """Окно аутентификации пользователя"""
    
    login_successful = pyqtSignal(object)  # Сигнал успешного входа
    
    def __init__(self, user_manager):
        super().__init__()
        self.user_manager = user_manager
        self.init_ui()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        self.setWindowTitle('Вход в систему')
        self.setFixedSize(400, 380)
        self.setModal(True)
        
        # Устанавливаем минималистичный стиль
        self.setStyleSheet("""
            QDialog {
                background-color: white;
            }
            QLabel {
                color: #2c3e50;
            }
            QLineEdit {
                padding: 14px;
                border: 1px solid #e0e0e0;
                border-radius: 8px;
                background-color: #f8f9fa;
                font-size: 14px;
                color: #2c3e50;
            }
            QLineEdit:focus {
                border: 1px solid #1f4788;
                background-color: white;
            }
            QPushButton {
                padding: 14px;
                border: none;
                border-radius: 8px;
                font-size: 14px;
                font-weight: 600;
                color: white;
            }
            QPushButton#loginButton {
                background-color: #1f4788;
            }
            QPushButton#loginButton:hover {
                background-color: #2d5aa8;
            }
            QPushButton#loginButton:pressed {
                background-color: #163661;
            }
            QPushButton#cancelButton {
                background-color: #95a5a6;
            }
            QPushButton#cancelButton:hover {
                background-color: #7f8c8d;
            }
        """)
        
        # Основной layout
        main_layout = QVBoxLayout()
        main_layout.setSpacing(0)
        main_layout.setContentsMargins(50, 50, 50, 50)
        
        # Заголовок
        title_label = QLabel('Database Manager')
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_font = QFont('Arial', 22, QFont.Weight.Bold)
        title_label.setFont(title_font)
        title_label.setStyleSheet('color: #1f4788; margin-bottom: 8px;')
        main_layout.addWidget(title_label)
        
        # Подзаголовок
        subtitle_label = QLabel('Вход в систему')
        subtitle_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle_font = QFont('Arial', 11)
        subtitle_label.setFont(subtitle_font)
        subtitle_label.setStyleSheet('color: #7f8c8d; margin-bottom: 40px;')
        main_layout.addWidget(subtitle_label)
        
        # Поле ввода логина
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText('Имя пользователя')
        self.username_input.setMinimumHeight(48)
        self.username_input.returnPressed.connect(self.handle_login)
        main_layout.addWidget(self.username_input)
        
        main_layout.addSpacing(12)
        
        # Поле ввода пароля
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText('Пароль')
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_input.setMinimumHeight(48)
        self.password_input.returnPressed.connect(self.handle_login)
        main_layout.addWidget(self.password_input)
        
        main_layout.addSpacing(24)
        
        # Кнопка входа
        self.login_button = QPushButton('Войти')
        self.login_button.setObjectName('loginButton')
        self.login_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.login_button.setMinimumHeight(48)
        self.login_button.clicked.connect(self.handle_login)
        main_layout.addWidget(self.login_button)
        
        main_layout.addSpacing(10)
        
        # Кнопка отмены
        self.cancel_button = QPushButton('Отмена')
        self.cancel_button.setObjectName('cancelButton')
        self.cancel_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.cancel_button.setMinimumHeight(48)
        self.cancel_button.clicked.connect(self.reject)
        main_layout.addWidget(self.cancel_button)
        
        self.setLayout(main_layout)
        
        # Устанавливаем фокус на поле ввода логина
        self.username_input.setFocus()
    
    def handle_login(self):
        """Обработка попытки входа"""
        username = self.username_input.text().strip()
        password = self.password_input.text()
        
        if not username or not password:
            QMessageBox.warning(
                self,
                'Ошибка',
                'Пожалуйста, введите имя пользователя и пароль'
            )
            return
        
        # Пытаемся аутентифицировать пользователя
        if self.user_manager.authenticate(username, password):
            user_info = self.user_manager.get_current_user_info()
            self.login_successful.emit(user_info)
            self.accept()
        else:
            QMessageBox.critical(
                self,
                'Ошибка входа',
                'Неверное имя пользователя или пароль'
            )
            self.password_input.clear()
            self.password_input.setFocus()
    
    def keyPressEvent(self, event):
        """Обработка нажатий клавиш"""
        if event.key() == Qt.Key.Key_Escape:
            self.reject()
        else:
            super().keyPressEvent(event)