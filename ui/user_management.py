"""
Виджет управления пользователями
"""
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QTableWidget, QTableWidgetItem,
                             QMessageBox, QDialog, QFormLayout, QLineEdit,
                             QComboBox, QDialogButtonBox, QHeaderView)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont


class UserDialog(QDialog):
    """Диалог для создания/редактирования пользователя"""
    
    def __init__(self, user_manager, user_data=None, parent=None):
        super().__init__(parent)
        self.user_manager = user_manager
        self.user_data = user_data
        self.is_edit = user_data is not None
        self.init_ui()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        self.setWindowTitle('Редактировать пользователя' if self.is_edit else 'Создать пользователя')
        self.setMinimumWidth(400)
        
        layout = QVBoxLayout()
        
        form_layout = QFormLayout()
        
        # Имя пользователя
        self.username_input = QLineEdit()
        if self.is_edit:
            self.username_input.setText(self.user_data['username'])
            self.username_input.setReadOnly(True)
            self.username_input.setStyleSheet("background-color: #f0f0f0;")
        form_layout.addRow('Имя пользователя *:', self.username_input)
        
        # Пароль
        self.password_input = QLineEdit()
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        if not self.is_edit:
            self.password_input.setPlaceholderText('Введите пароль')
        else:
            self.password_input.setPlaceholderText('Оставьте пустым, чтобы не менять')
        form_layout.addRow('Пароль' + (' *:' if not self.is_edit else ':'), self.password_input)
        
        # Подтверждение пароля
        self.password_confirm_input = QLineEdit()
        self.password_confirm_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_confirm_input.setPlaceholderText('Подтвердите пароль')
        form_layout.addRow('Подтверждение пароля:', self.password_confirm_input)
        
        # Полное имя
        self.fullname_input = QLineEdit()
        if self.is_edit:
            self.fullname_input.setText(self.user_data.get('full_name', ''))
        form_layout.addRow('Полное имя:', self.fullname_input)
        
        # Email
        self.email_input = QLineEdit()
        if self.is_edit:
            self.email_input.setText(self.user_data.get('email', ''))
        form_layout.addRow('Email:', self.email_input)
        
        # Роль
        self.role_combo = QComboBox()
        roles = self.user_manager.get_available_roles()
        for role_id, role_name in roles:
            self.role_combo.addItem(role_name, role_id)
        
        if self.is_edit:
            current_role = self.user_data['role']
            index = self.role_combo.findData(current_role)
            if index >= 0:
                self.role_combo.setCurrentIndex(index)
        
        form_layout.addRow('Роль *:', self.role_combo)
        
        layout.addLayout(form_layout)
        
        # Информация об обязательных полях
        info_label = QLabel('* - обязательные поля')
        info_label.setStyleSheet('color: #666; font-size: 10px; font-style: italic;')
        layout.addWidget(info_label)
        
        # Кнопки
        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | 
            QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self.validate_and_accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)
        
        self.setLayout(layout)
    
    def validate_and_accept(self):
        """Валидация и принятие данных"""
        username = self.username_input.text().strip()
        password = self.password_input.text()
        password_confirm = self.password_confirm_input.text()
        
        # Проверка обязательных полей
        if not self.is_edit and not username:
            QMessageBox.warning(self, 'Ошибка', 'Введите имя пользователя')
            return
        
        if not self.is_edit and not password:
            QMessageBox.warning(self, 'Ошибка', 'Введите пароль')
            return
        
        # Проверка совпадения паролей
        if password and password != password_confirm:
            QMessageBox.warning(self, 'Ошибка', 'Пароли не совпадают')
            return
        
        # Проверка длины пароля
        if password and len(password) < 6:
            QMessageBox.warning(self, 'Ошибка', 'Пароль должен содержать минимум 6 символов')
            return
        
        self.accept()
    
    def get_data(self):
        """Получить данные формы"""
        data = {
            'username': self.username_input.text().strip(),
            'role': self.role_combo.currentData(),
            'full_name': self.fullname_input.text().strip() or None,
            'email': self.email_input.text().strip() or None
        }
        
        password = self.password_input.text()
        if password:
            data['password'] = password
        
        return data


class UserManagementWidget(QWidget):
    """Виджет управления пользователями"""
    
    def __init__(self, user_manager):
        super().__init__()
        self.user_manager = user_manager
        self.init_ui()
        self.load_users()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # Заголовок
        title = QLabel('Управление пользователями')
        title.setFont(QFont('Arial', 18, QFont.Weight.Bold))
        title.setStyleSheet('color: #1f4788;')
        layout.addWidget(title)
        
        # Описание
        desc = QLabel('Управление учетными записями пользователей и их правами доступа')
        desc.setStyleSheet('color: #666; margin-bottom: 10px;')
        layout.addWidget(desc)
        
        # Панель действий
        action_panel = QHBoxLayout()
        
        add_btn = QPushButton('➕ Добавить пользователя')
        add_btn.clicked.connect(self.add_user)
        add_btn.setStyleSheet("""
            QPushButton {
                background-color: #28a745;
                color: white;
                padding: 10px 20px;
                border: none;
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #218838;
            }
        """)
        action_panel.addWidget(add_btn)
        
        edit_btn = QPushButton('Редактировать')
        edit_btn.clicked.connect(self.edit_user)
        action_panel.addWidget(edit_btn)
        
        delete_btn = QPushButton('Удалить')
        delete_btn.clicked.connect(self.delete_user)
        delete_btn.setStyleSheet("""
            QPushButton {
                background-color: #dc3545;
                color: white;
                padding: 10px 20px;
                border: none;
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #c82333;
            }
        """)
        action_panel.addWidget(delete_btn)
        
        action_panel.addStretch()
        
        refresh_btn = QPushButton('🔄 Обновить')
        refresh_btn.clicked.connect(self.load_users)
        action_panel.addWidget(refresh_btn)
        
        layout.addLayout(action_panel)
        
        # Таблица пользователей
        self.users_table = QTableWidget()
        self.users_table.setColumnCount(6)
        self.users_table.setHorizontalHeaderLabels([
            'ID', 'Имя пользователя', 'Полное имя', 'Email', 'Роль', 'Последний вход'
        ])
        self.users_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.users_table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
        self.users_table.setAlternatingRowColors(True)
        self.users_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.users_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        
        self.users_table.setStyleSheet("""
            QTableWidget {
                border: 1px solid #ddd;
                border-radius: 5px;
                background-color: white;
                gridline-color: #e0e0e0;
            }
            QHeaderView::section {
                background-color: #1f4788;
                color: white;
                padding: 10px;
                border: none;
                font-weight: bold;
            }
            QTableWidget::item {
                padding: 8px;
            }
            QTableWidget::item:selected {
                background-color: #b3d9ff;
                color: black;
            }
        """)
        
        layout.addWidget(self.users_table)
        
        # Информация о ролях
        info_frame = QWidget()
        info_frame.setStyleSheet("""
            QWidget {
                background-color: #e7f3ff;
                border-radius: 5px;
                border: 1px solid #b3d9ff;
                padding: 15px;
            }
        """)
        
        info_layout = QVBoxLayout()
        
        info_title = QLabel('Информация о ролях:')
        info_title.setFont(QFont('Arial', 11, QFont.Weight.Bold))
        info_title.setStyleSheet('color: #004085;')
        info_layout.addWidget(info_title)
        
        roles_info = QLabel(
            '<b>Администратор:</b> Полный доступ ко всем функциям<br>'
            '<b>Пользователь:</b> Только просмотр данных<br>'
            '<b>Оператор:</b> Ввод показателей (production_batch, order_information)<br>'
            '<b>Технолог:</b> Ввод ГОСТов и норм (method, enviromental_standards)'
        )
        roles_info.setStyleSheet('color: #004085; font-size: 11px;')
        info_layout.addWidget(roles_info)
        
        info_frame.setLayout(info_layout)
        layout.addWidget(info_frame)
        
        self.setLayout(layout)
    
    def load_users(self):
        """Загрузить список пользователей"""
        users = self.user_manager.get_all_users()
        
        self.users_table.setRowCount(len(users))
        
        for row_idx, user in enumerate(users):
            self.users_table.setItem(row_idx, 0, QTableWidgetItem(str(user['id'])))
            self.users_table.setItem(row_idx, 1, QTableWidgetItem(user['username']))
            self.users_table.setItem(row_idx, 2, QTableWidgetItem(user.get('full_name', '')))
            self.users_table.setItem(row_idx, 3, QTableWidgetItem(user.get('email', '')))
            
            role_name = self.user_manager.get_role_display_name(user['role'])
            self.users_table.setItem(row_idx, 4, QTableWidgetItem(role_name))
            
            last_login = user.get('last_login', '')
            if last_login:
                last_login = str(last_login)
            self.users_table.setItem(row_idx, 5, QTableWidgetItem(last_login))
    
    def add_user(self):
        """Добавить нового пользователя"""
        dialog = UserDialog(self.user_manager, parent=self)
        
        if dialog.exec() == QDialog.DialogCode.Accepted:
            data = dialog.get_data()
            
            try:
                success = self.user_manager.create_user(
                    username=data['username'],
                    password=data['password'],
                    role=data['role'],
                    full_name=data.get('full_name'),
                    email=data.get('email')
                )
                
                if success:
                    QMessageBox.information(self, 'Успех', 'Пользователь успешно создан')
                    self.load_users()
                else:
                    QMessageBox.critical(self, 'Ошибка', 'Не удалось создать пользователя')
            except Exception as e:
                QMessageBox.critical(self, 'Ошибка', f'Ошибка создания пользователя: {e}')
    
    def edit_user(self):
        """Редактировать пользователя"""
        selected_rows = self.users_table.selectedItems()
        if not selected_rows:
            QMessageBox.warning(self, 'Предупреждение', 'Выберите пользователя для редактирования')
            return
        
        row_idx = self.users_table.currentRow()
        user_id = int(self.users_table.item(row_idx, 0).text())
        
        # Получаем данные пользователя
        users = self.user_manager.get_all_users()
        user_data = next((u for u in users if u['id'] == user_id), None)
        
        if not user_data:
            QMessageBox.critical(self, 'Ошибка', 'Пользователь не найден')
            return
        
        dialog = UserDialog(self.user_manager, user_data, parent=self)
        
        if dialog.exec() == QDialog.DialogCode.Accepted:
            data = dialog.get_data()
            
            # Удаляем username из данных для обновления
            data.pop('username', None)
            
            try:
                success = self.user_manager.update_user(user_id, **data)
                
                if success:
                    QMessageBox.information(self, 'Успех', 'Пользователь успешно обновлен')
                    self.load_users()
                else:
                    QMessageBox.critical(self, 'Ошибка', 'Не удалось обновить пользователя')
            except Exception as e:
                QMessageBox.critical(self, 'Ошибка', f'Ошибка обновления пользователя: {e}')
    
    def delete_user(self):
        """Удалить пользователя"""
        selected_rows = self.users_table.selectedItems()
        if not selected_rows:
            QMessageBox.warning(self, 'Предупреждение', 'Выберите пользователя для удаления')
            return
        
        row_idx = self.users_table.currentRow()
        user_id = int(self.users_table.item(row_idx, 0).text())
        username = self.users_table.item(row_idx, 1).text()
        
        reply = QMessageBox.question(
            self,
            'Подтверждение',
            f'Вы уверены, что хотите удалить пользователя "{username}"?',
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            try:
                success = self.user_manager.delete_user(user_id)
                
                if success:
                    QMessageBox.information(self, 'Успех', 'Пользователь успешно удален')
                    self.load_users()
                else:
                    QMessageBox.critical(self, 'Ошибка', 'Не удалось удалить пользователя')
            except Exception as e:
                QMessageBox.critical(self, 'Ошибка', f'Ошибка удаления пользователя: {e}')