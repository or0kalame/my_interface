"""
Виджет для просмотра и редактирования таблиц
"""
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                             QPushButton, QTableWidget, QTableWidgetItem,
                             QComboBox, QLineEdit, QMessageBox, QDialog,
                             QFormLayout, QDialogButtonBox, QHeaderView, QMenu,
                             QScrollArea, QFrame, QCheckBox)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QColor, QAction
from utils.translations import get_column_translation, get_table_columns_translation


class CreateTableDialog(QDialog):
    """Диалог для создания новой таблицы"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.column_inputs = []
        self.init_ui()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        self.setWindowTitle('Создать новую таблицу')
        self.setMinimumWidth(600)
        self.setMinimumHeight(500)
        
        layout = QVBoxLayout()
        
        # Название таблицы
        table_name_layout = QHBoxLayout()
        table_name_layout.addWidget(QLabel('Название таблицы:'))
        self.table_name_input = QLineEdit()
        self.table_name_input.setPlaceholderText('Введите название таблицы')
        table_name_layout.addWidget(self.table_name_input)
        layout.addLayout(table_name_layout)
        
        # Заголовок для столбцов
        columns_label = QLabel('Столбцы таблицы:')
        columns_label.setFont(QFont('Arial', 12, QFont.Weight.Bold))
        columns_label.setStyleSheet('margin-top: 10px;')
        layout.addWidget(columns_label)
        
        # Область прокрутки для столбцов
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setMinimumHeight(300)
        
        self.columns_widget = QWidget()
        self.columns_layout = QVBoxLayout()
        self.columns_widget.setLayout(self.columns_layout)
        scroll_area.setWidget(self.columns_widget)
        
        layout.addWidget(scroll_area)
        
        # Кнопка добавления столбца
        add_column_btn = QPushButton('➕ Добавить столбец')
        add_column_btn.clicked.connect(self.add_column_input)
        layout.addWidget(add_column_btn)
        
        # Добавляем первый столбец по умолчанию (id с AUTO_INCREMENT)
        self.add_default_id_column()
        
        # Кнопки
        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok |
            QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self.validate_and_accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)
        
        self.setLayout(layout)
    
    def add_column_input(self):
        """Добавить поле для ввода столбца"""
        column_frame = QFrame()
        column_frame.setStyleSheet("""
            QFrame {
                background-color: #f8f9fa;
                border: 1px solid #dee2e6;
                border-radius: 5px;
                padding: 10px;
                margin: 5px;
            }
        """)
        
        column_layout = QHBoxLayout()
        
        # Название столбца
        name_input = QLineEdit()
        name_input.setPlaceholderText('Название столбца')
        name_input.setMinimumWidth(150)
        column_layout.addWidget(name_input)
        
        # Тип данных
        type_combo = QComboBox()
        type_combo.addItems([
            'INT',
            'VARCHAR(255)',
            'TEXT',
            'DATE',
            'DATETIME',
            'DECIMAL(10,2)',
            'FLOAT',
            'DOUBLE',
            'BOOLEAN',
            'BIGINT',
            'SMALLINT',
            'TINYINT',
            'CHAR(50)',
            'LONGTEXT',
            'TIMESTAMP'
        ])
        type_combo.setMinimumWidth(120)
        column_layout.addWidget(type_combo)
        
        # Дополнительные опции
        primary_key_cb = QCheckBox('PRIMARY KEY')
        column_layout.addWidget(primary_key_cb)
        
        not_null_cb = QCheckBox('NOT NULL')
        column_layout.addWidget(not_null_cb)
        
        auto_increment_cb = QCheckBox('AUTO_INCREMENT')
        column_layout.addWidget(auto_increment_cb)
        
        # Кнопка удаления столбца
        remove_btn = QPushButton('❌')
        remove_btn.setMaximumWidth(40)
        remove_btn.setStyleSheet('background-color: #dc3545; color: white;')
        remove_btn.clicked.connect(lambda: self.remove_column_input(column_frame))
        column_layout.addWidget(remove_btn)
        
        column_frame.setLayout(column_layout)
        self.columns_layout.addWidget(column_frame)
        
        # Сохраняем ссылки на элементы
        self.column_inputs.append({
            'frame': column_frame,
            'name': name_input,
            'type': type_combo,
            'primary_key': primary_key_cb,
            'not_null': not_null_cb,
            'auto_increment': auto_increment_cb
        })
    
    def add_default_id_column(self):
        """Добавить столбец id по умолчанию с AUTO_INCREMENT, PRIMARY KEY и NOT NULL"""
        column_frame = QFrame()
        column_frame.setStyleSheet("""
            QFrame {
                background-color: #e7f3ff;
                border: 2px solid #1f4788;
                border-radius: 5px;
                padding: 10px;
                margin: 5px;
            }
        """)
        
        column_layout = QHBoxLayout()
        
        # Название столбца
        name_input = QLineEdit()
        name_input.setText('id')
        name_input.setMinimumWidth(150)
        column_layout.addWidget(name_input)
        
        # Тип данных
        type_combo = QComboBox()
        type_combo.addItems([
            'INT',
            'VARCHAR(255)',
            'TEXT',
            'DATE',
            'DATETIME',
            'DECIMAL(10,2)',
            'FLOAT',
            'DOUBLE',
            'BOOLEAN',
            'BIGINT',
            'SMALLINT',
            'TINYINT',
            'CHAR(50)',
            'LONGTEXT',
            'TIMESTAMP'
        ])
        type_combo.setCurrentText('INT')
        type_combo.setMinimumWidth(120)
        column_layout.addWidget(type_combo)
        
        # Дополнительные опции - все включены по умолчанию
        primary_key_cb = QCheckBox('PRIMARY KEY')
        primary_key_cb.setChecked(True)
        column_layout.addWidget(primary_key_cb)
        
        not_null_cb = QCheckBox('NOT NULL')
        not_null_cb.setChecked(True)
        column_layout.addWidget(not_null_cb)
        
        auto_increment_cb = QCheckBox('AUTO_INCREMENT')
        auto_increment_cb.setChecked(True)
        column_layout.addWidget(auto_increment_cb)
        
        # Кнопка удаления столбца
        remove_btn = QPushButton('❌')
        remove_btn.setMaximumWidth(40)
        remove_btn.setStyleSheet('background-color: #dc3545; color: white;')
        remove_btn.clicked.connect(lambda: self.remove_column_input(column_frame))
        column_layout.addWidget(remove_btn)
        
        column_frame.setLayout(column_layout)
        self.columns_layout.addWidget(column_frame)
        
        # Сохраняем ссылки на элементы
        self.column_inputs.append({
            'frame': column_frame,
            'name': name_input,
            'type': type_combo,
            'primary_key': primary_key_cb,
            'not_null': not_null_cb,
            'auto_increment': auto_increment_cb
        })
    
    def remove_column_input(self, frame):
        """Удалить поле ввода столбца"""
        if len(self.column_inputs) > 1:
            # Находим и удаляем из списка
            for i, col_input in enumerate(self.column_inputs):
                if col_input['frame'] == frame:
                    self.column_inputs.pop(i)
                    break
            
            # Удаляем виджет
            frame.deleteLater()
        else:
            QMessageBox.warning(self, 'Предупреждение', 'Таблица должна содержать хотя бы один столбец')
    
    def validate_and_accept(self):
        """Валидация данных перед принятием"""
        table_name = self.table_name_input.text().strip()
        
        if not table_name:
            QMessageBox.warning(self, 'Ошибка', 'Введите название таблицы')
            return
        
        # Проверка на допустимые символы в названии таблицы
        import re
        if not re.match(r'^[a-zA-Z_][a-zA-Z0-9_]*$', table_name):
            QMessageBox.warning(
                self,
                'Ошибка',
                'Название таблицы должно начинаться с буквы или подчеркивания\n'
                'и содержать только буквы, цифры и подчеркивания'
            )
            return
        
        # Проверка столбцов
        has_primary_key = False
        for col_input in self.column_inputs:
            col_name = col_input['name'].text().strip()
            
            if not col_name:
                QMessageBox.warning(self, 'Ошибка', 'Все столбцы должны иметь название')
                return
            
            if not re.match(r'^[a-zA-Z_][a-zA-Z0-9_]*$', col_name):
                QMessageBox.warning(
                    self,
                    'Ошибка',
                    f'Название столбца "{col_name}" содержит недопустимые символы'
                )
                return
            
            if col_input['primary_key'].isChecked():
                has_primary_key = True
        
        if not has_primary_key:
            reply = QMessageBox.question(
                self,
                'Предупреждение',
                'Таблица не содержит PRIMARY KEY. Продолжить?',
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            if reply == QMessageBox.StandardButton.No:
                return
        
        self.accept()
    
    def get_table_definition(self):
        """Получить определение таблицы"""
        table_name = self.table_name_input.text().strip()
        columns = {}
        
        for col_input in self.column_inputs:
            col_name = col_input['name'].text().strip()
            col_type = col_input['type'].currentText()
            
            # Формируем определение столбца
            col_def = col_type
            
            if col_input['not_null'].isChecked():
                col_def += ' NOT NULL'
            
            if col_input['auto_increment'].isChecked():
                col_def += ' AUTO_INCREMENT'
            
            if col_input['primary_key'].isChecked():
                col_def += ' PRIMARY KEY'
            
            columns[col_name] = col_def
        
        return table_name, columns


class AddColumnDialog(QDialog):
    """Диалог для добавления нового столбца в таблицу"""
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.init_ui()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        self.setWindowTitle('Добавить столбец')
        self.setMinimumWidth(500)
        
        layout = QVBoxLayout()
        
        form_layout = QFormLayout()
        
        # Название столбца
        self.column_name_input = QLineEdit()
        self.column_name_input.setPlaceholderText('Введите название столбца')
        form_layout.addRow('Название столбца:', self.column_name_input)
        
        # Тип данных
        self.column_type_combo = QComboBox()
        self.column_type_combo.addItems([
            'INT',
            'VARCHAR(255)',
            'TEXT',
            'DATE',
            'DATETIME',
            'DECIMAL(10,2)',
            'FLOAT',
            'DOUBLE',
            'BOOLEAN',
            'BIGINT',
            'SMALLINT',
            'TINYINT',
            'CHAR(50)',
            'LONGTEXT',
            'TIMESTAMP',
            'ENUM',
            'SET'
        ])
        form_layout.addRow('Тип данных:', self.column_type_combo)
        
        # Дополнительные параметры
        self.not_null_cb = QCheckBox('NOT NULL')
        form_layout.addRow('Обязательное поле:', self.not_null_cb)
        
        self.default_value_input = QLineEdit()
        self.default_value_input.setPlaceholderText('Оставьте пустым, если не требуется')
        form_layout.addRow('Значение по умолчанию:', self.default_value_input)
        
        # Позиция столбца
        self.position_combo = QComboBox()
        self.position_combo.addItems(['В конец таблицы', 'После столбца...', 'В начало таблицы'])
        form_layout.addRow('Позиция:', self.position_combo)
        
        self.after_column_input = QLineEdit()
        self.after_column_input.setPlaceholderText('Название столбца')
        self.after_column_input.setEnabled(False)
        form_layout.addRow('После столбца:', self.after_column_input)
        
        # Связываем изменение позиции с активацией поля
        self.position_combo.currentTextChanged.connect(self.on_position_changed)
        
        layout.addLayout(form_layout)
        
        # Информационное сообщение
        info_label = QLabel(
            'Примечание: Добавление столбца изменит структуру таблицы.\n'
            'Убедитесь, что это не нарушит целостность данных.'
        )
        info_label.setStyleSheet("""
            background-color: #fff3cd;
            padding: 10px;
            border-radius: 5px;
            border: 1px solid #ffc107;
            color: #856404;
        """)
        info_label.setWordWrap(True)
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
    
    def on_position_changed(self, text):
        """Обработка изменения позиции"""
        self.after_column_input.setEnabled(text == 'После столбца...')
    
    def validate_and_accept(self):
        """Валидация данных"""
        column_name = self.column_name_input.text().strip()
        
        if not column_name:
            QMessageBox.warning(self, 'Ошибка', 'Введите название столбца')
            return
        
        # Проверка на допустимые символы
        import re
        if not re.match(r'^[a-zA-Z_][a-zA-Z0-9_]*$', column_name):
            QMessageBox.warning(
                self,
                'Ошибка',
                'Название столбца должно начинаться с буквы или подчеркивания\n'
                'и содержать только буквы, цифры и подчеркивания'
            )
            return
        
        # Проверка позиции
        if self.position_combo.currentText() == 'После столбца...':
            after_column = self.after_column_input.text().strip()
            if not after_column:
                QMessageBox.warning(self, 'Ошибка', 'Укажите название столбца для позиции')
                return
        
        self.accept()
    
    def get_column_definition(self):
        """Получить определение столбца"""
        column_name = self.column_name_input.text().strip()
        column_type = self.column_type_combo.currentText()
        
        # Формируем полное определение типа
        full_type = column_type
        
        if self.not_null_cb.isChecked():
            full_type += ' NOT NULL'
        
        default_value = self.default_value_input.text().strip()
        if default_value:
            # Добавляем кавычки для строковых типов
            if 'VARCHAR' in column_type or 'TEXT' in column_type or 'CHAR' in column_type:
                full_type += f" DEFAULT '{default_value}'"
            else:
                full_type += f" DEFAULT {default_value}"
        
        # Определяем позицию
        position = None
        position_type = self.position_combo.currentText()
        if position_type == 'В начало таблицы':
            position = 'FIRST'
        elif position_type == 'После столбца...':
            after_column = self.after_column_input.text().strip()
            position = f'AFTER {after_column}'
        
        return column_name, full_type, position


class AddOrderDialog(QDialog):
    """Специальный диалог для добавления заказа с валидацией"""
    
    def __init__(self, db_connection, parent=None):
        super().__init__(parent)
        self.db = db_connection
        self.inputs = {}
        self.init_ui()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        self.setWindowTitle('Добавить заказ')
        self.setMinimumWidth(600)
        
        layout = QVBoxLayout()
        
        # Информационное сообщение
        info_label = QLabel(
            '⚠️ Внимание: Для автоматической генерации отчета о доставке\n'
            'необходимо обязательно указать город доставки!'
        )
        info_label.setStyleSheet("""
            background-color: #fff3cd;
            padding: 10px;
            border-radius: 5px;
            border: 1px solid #ffc107;
            color: #856404;
            font-weight: bold;
        """)
        info_label.setWordWrap(True)
        layout.addWidget(info_label)
        
        form_layout = QFormLayout()
        
        # customers_id (будет заполнен автоматически)
        self.customer_id_label = QLabel('Будет назначен автоматически')
        self.customer_id_label.setStyleSheet('color: #666; font-style: italic;')
        form_layout.addRow('ID клиента:', self.customer_id_label)
        
        # required_volume - обязательное поле
        self.volume_input = QLineEdit()
        self.volume_input.setPlaceholderText('Введите объем в тоннах (например: 800)')
        volume_label = QLabel('Требуемый объем (т) *')
        volume_label.setStyleSheet('color: red; font-weight: bold;')
        form_layout.addRow(volume_label, self.volume_input)
        
        # deadline
        self.deadline_input = QLineEdit()
        self.deadline_input.setPlaceholderText('YYYY-MM-DD HH:MM:SS (например: 2025-12-31 23:59:59)')
        form_layout.addRow('Крайний срок:', self.deadline_input)
        
        # quality_standards
        self.quality_input = QLineEdit()
        self.quality_input.setPlaceholderText('{"purity": "99.3%", "density": "2.54"}')
        form_layout.addRow('Стандарты качества (JSON):', self.quality_input)
        
        # region_name
        self.region_input = QLineEdit()
        self.region_input.setPlaceholderText('Например: Ресублика Башкортостан')
        form_layout.addRow('Название региона:', self.region_input)
        
        # delivery_city_id - обязательное поле для генерации отчета
        self.city_combo = QComboBox()
        self.city_combo.setMinimumWidth(300)
        city_label = QLabel('Город доставки *')
        city_label.setStyleSheet('color: red; font-weight: bold;')
        form_layout.addRow(city_label, self.city_combo)
        
        # delivery_date
        self.delivery_date_input = QLineEdit()
        self.delivery_date_input.setPlaceholderText('YYYY-MM-DD (например: 2025-12-31)')
        form_layout.addRow('Дата доставки:', self.delivery_date_input)
        
        # order_status
        self.status_combo = QComboBox()
        self.status_combo.addItems(['new', 'in_progress', 'completed', 'cancelled'])
        form_layout.addRow('Статус заказа:', self.status_combo)
        
        layout.addLayout(form_layout)
        
        # Кнопки
        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok |
            QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self.validate_and_accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)
        
        self.setLayout(layout)
        
        # Загружаем список городов
        self.load_cities()
    
    def load_cities(self):
        """Загрузить список городов из БД"""
        try:
            self.db.connect()
            query = "SELECT id, city_name FROM cities ORDER BY city_name"
            cities = self.db.execute_query(query)
            self.db.disconnect()
            
            self.city_combo.clear()
            self.city_combo.addItem('-- Выберите город --', None)
            
            if cities:
                for city in cities:
                    city_id = city['id']
                    city_name = city['city_name']
                    self.city_combo.addItem(city_name, city_id)
        except Exception as e:
            QMessageBox.warning(self, 'Ошибка', f'Не удалось загрузить список городов: {e}')
    
    def validate_and_accept(self):
        """Валидация данных перед принятием"""
        # Проверяем обязательные поля
        if not self.volume_input.text().strip():
            QMessageBox.warning(self, 'Ошибка', 'Укажите требуемый объем')
            return
        
        try:
            volume = int(self.volume_input.text().strip())
            if volume <= 0:
                raise ValueError()
        except ValueError:
            QMessageBox.warning(self, 'Ошибка', 'Требуемый объем должен быть положительным числом')
            return
        
        # Проверяем город доставки
        if self.city_combo.currentData() is None:
            QMessageBox.warning(
                self,
                'Ошибка',
                'Необходимо выбрать город доставки!\n\n'
                'Без указания города доставки отчет о маршруте не будет сгенерирован автоматически.'
            )
            return
        
        self.accept()
    
    def get_data(self):
        """Получить введенные данные"""
        data = {}
        
        # required_volume
        if self.volume_input.text().strip():
            data['required_volume'] = self.volume_input.text().strip()
        
        # deadline
        if self.deadline_input.text().strip():
            data['deadline'] = self.deadline_input.text().strip()
        
        # quality_standards
        if self.quality_input.text().strip():
            data['quality_standards'] = self.quality_input.text().strip()
        
        # region_name
        if self.region_input.text().strip():
            data['region_name'] = self.region_input.text().strip()
        
        # delivery_city_id - обязательное поле
        city_id = self.city_combo.currentData()
        if city_id is not None:
            data['delivery_city_id'] = str(city_id)
        
        # delivery_date
        if self.delivery_date_input.text().strip():
            data['delivery_date'] = self.delivery_date_input.text().strip()
        
        # order_status
        data['order_status'] = self.status_combo.currentText()
        
        return data


class AddRowDialog(QDialog):
    """Диалог для добавления новой строки"""
    
    def __init__(self, columns, parent=None):
        super().__init__(parent)
        self.columns = columns
        self.inputs = {}
        self.init_ui()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        self.setWindowTitle('Добавить запись')
        self.setMinimumWidth(500)
        
        layout = QVBoxLayout()
        
        form_layout = QFormLayout()
        
        for col in self.columns:
            col_name = col['Field']
            col_type = col['Type']
            
            # Пропускаем AUTO_INCREMENT поля
            if col.get('Extra') == 'auto_increment':
                continue
            
            input_field = QLineEdit()
            input_field.setPlaceholderText(f"Введите {col_name} ({col_type})")
            
            # Если поле обязательное
            if col['Null'] == 'NO' and col.get('Extra') != 'auto_increment':
                label = QLabel(f"{col_name} *")
                label.setStyleSheet("color: red; font-weight: bold;")
            else:
                label = QLabel(col_name)
            
            form_layout.addRow(label, input_field)
            self.inputs[col_name] = input_field
        
        layout.addLayout(form_layout)
        
        # Кнопки
        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | 
            QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)
        
        self.setLayout(layout)
    
    def get_data(self):
        """Получить введенные данные"""
        data = {}
        for col_name, input_field in self.inputs.items():
            value = input_field.text().strip()
            if value:
                data[col_name] = value
        return data


class EditRowDialog(QDialog):
    """Диалог для редактирования строки"""
    
    def __init__(self, columns, row_data, parent=None):
        super().__init__(parent)
        self.columns = columns
        self.row_data = row_data
        self.inputs = {}
        self.init_ui()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        self.setWindowTitle('Редактировать запись')
        self.setMinimumWidth(500)
        
        layout = QVBoxLayout()
        
        form_layout = QFormLayout()
        
        for col in self.columns:
            col_name = col['Field']
            col_type = col['Type']
            
            input_field = QLineEdit()
            input_field.setText(str(self.row_data.get(col_name, '')))
            input_field.setPlaceholderText(f"{col_type}")
            
            # Если это PRIMARY KEY, делаем поле только для чтения
            if col['Key'] == 'PRI':
                input_field.setReadOnly(True)
                input_field.setStyleSheet("background-color: #f0f0f0;")
            
            form_layout.addRow(QLabel(col_name), input_field)
            self.inputs[col_name] = input_field
        
        layout.addLayout(form_layout)
        
        # Кнопки
        buttons = QDialogButtonBox(
            QDialogButtonBox.StandardButton.Ok | 
            QDialogButtonBox.StandardButton.Cancel
        )
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)
        
        self.setLayout(layout)
    
    def get_data(self):
        """Получить обновленные данные"""
        data = {}
        for col_name, input_field in self.inputs.items():
            if not input_field.isReadOnly():
                value = input_field.text().strip()
                if value:
                    data[col_name] = value
        return data


class TableViewer(QWidget):
    """Виджет для просмотра и редактирования таблиц"""
    
    def __init__(self, db_connection, user_manager):
        super().__init__()
        self.db = db_connection
        self.user_manager = user_manager
        self.current_table = None
        self.current_data = []
        self.current_structure = []
        self.current_page = 0
        self.page_size = 100
        self.sort_column = None
        self.sort_order = Qt.SortOrder.AscendingOrder
        self.filters = {}
        self.init_ui()
        self.load_tables()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(15)
        
        # Заголовок
        title = QLabel('Просмотр и редактирование таблиц')
        title.setFont(QFont('Arial', 18, QFont.Weight.Bold))
        title.setStyleSheet('color: #1f4788;')
        layout.addWidget(title)
        
        # Панель управления
        control_panel = QHBoxLayout()
        
        # Выбор таблицы
        control_panel.addWidget(QLabel('Таблица:'))
        self.table_combo = QComboBox()
        self.table_combo.setMinimumWidth(200)
        self.table_combo.currentTextChanged.connect(self.on_table_changed)
        control_panel.addWidget(self.table_combo)
        
        control_panel.addSpacing(20)
        
        # Поиск
        control_panel.addWidget(QLabel('Поиск:'))
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText('Введите текст для поиска...')
        self.search_input.setMinimumWidth(250)
        self.search_input.returnPressed.connect(self.perform_search)
        control_panel.addWidget(self.search_input)
        
        search_btn = QPushButton('Найти')
        search_btn.clicked.connect(self.perform_search)
        control_panel.addWidget(search_btn)
        
        clear_btn = QPushButton('Очистить')
        clear_btn.clicked.connect(self.clear_search)
        control_panel.addWidget(clear_btn)
        
        control_panel.addStretch()
        
        # Кнопка обновления
        refresh_btn = QPushButton('🔄 Обновить')
        refresh_btn.clicked.connect(self.refresh_data)
        control_panel.addWidget(refresh_btn)
        
        layout.addLayout(control_panel)
        
        # Панель действий (для администратора)
        if self.user_manager.has_permission('insert') or \
           self.user_manager.has_permission('update') or \
           self.user_manager.has_permission('delete'):
            
            action_panel = QHBoxLayout()
            
            if self.user_manager.has_permission('insert'):
                add_btn = QPushButton('➕ Добавить запись')
                add_btn.clicked.connect(self.add_row)
                action_panel.addWidget(add_btn)
            
            if self.user_manager.has_permission('update'):
                edit_btn = QPushButton('Редактировать')
                edit_btn.clicked.connect(self.edit_row)
                action_panel.addWidget(edit_btn)
            
            if self.user_manager.has_permission('delete'):
                delete_btn = QPushButton('Удалить')
                delete_btn.clicked.connect(self.delete_row)
                delete_btn.setStyleSheet('background-color: #dc3545; color: white;')
                action_panel.addWidget(delete_btn)
            
            action_panel.addStretch()
            
            if self.user_manager.has_permission('add_column'):
                add_col_btn = QPushButton('➕ Добавить столбец')
                add_col_btn.clicked.connect(self.add_column)
                action_panel.addWidget(add_col_btn)
            
            if self.user_manager.has_permission('create_table'):
                create_table_btn = QPushButton('📋 Создать таблицу')
                create_table_btn.clicked.connect(self.create_table)
                action_panel.addWidget(create_table_btn)
            
            if self.user_manager.has_permission('drop_table'):
                drop_table_btn = QPushButton('Удалить таблицу')
                drop_table_btn.clicked.connect(self.drop_table)
                drop_table_btn.setStyleSheet('background-color: #dc3545; color: white;')
                action_panel.addWidget(drop_table_btn)
            
            layout.addLayout(action_panel)
        
        # Таблица данных
        self.data_table = QTableWidget()
        self.data_table.setAlternatingRowColors(True)
        self.data_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.data_table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
        self.data_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Interactive)
        self.data_table.horizontalHeader().setStretchLastSection(True)
        self.data_table.setSortingEnabled(True)
        self.data_table.horizontalHeader().sectionClicked.connect(self.on_header_clicked)
        self.data_table.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.data_table.customContextMenuRequested.connect(self.show_context_menu)
        
        self.data_table.setStyleSheet("""
            QTableWidget {
                border: 1px solid #ddd;
                border-radius: 5px;
                background-color: white;
                gridline-color: #e0e0e0;
            }
            QHeaderView::section {
                background-color: #1f4788;
                color: white;
                padding: 8px;
                border: none;
                font-weight: bold;
            }
            QTableWidget::item {
                padding: 5px;
            }
            QTableWidget::item:selected {
                background-color: #b3d9ff;
                color: black;
            }
        """)
        
        layout.addWidget(self.data_table)
        
        # Панель пагинации
        pagination_panel = QHBoxLayout()
        
        self.info_label = QLabel('Записей: 0')
        pagination_panel.addWidget(self.info_label)
        
        pagination_panel.addStretch()
        
        self.prev_btn = QPushButton('◀ Предыдущая')
        self.prev_btn.clicked.connect(self.previous_page)
        self.prev_btn.setEnabled(False)
        pagination_panel.addWidget(self.prev_btn)
        
        self.page_label = QLabel('Страница: 1')
        pagination_panel.addWidget(self.page_label)
        
        self.next_btn = QPushButton('Следующая ▶')
        self.next_btn.clicked.connect(self.next_page)
        self.next_btn.setEnabled(False)
        pagination_panel.addWidget(self.next_btn)
        
        layout.addLayout(pagination_panel)
        
        self.setLayout(layout)
    
    def load_tables(self):
        """Загрузить список таблиц"""
        try:
            self.db.connect()
            tables = self.db.get_tables()
            
            # Фильтруем таблицы в зависимости от прав пользователя
            filtered_tables = []
            for table in tables:
                if table != 'app_users' and self.user_manager.can_access_table(table, 'view'):
                    filtered_tables.append(table)
            
            self.table_combo.clear()
            self.table_combo.addItems(filtered_tables)
            
            self.db.disconnect()
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Не удалось загрузить список таблиц: {e}')
    
    def on_table_changed(self, table_name):
        """Обработка изменения выбранной таблицы"""
        if table_name:
            self.current_table = table_name
            self.current_page = 0
            self.filters = {}
            self.search_input.clear()
            self.load_table_data()
    
    def load_table_data(self):
        """Загрузить данные таблицы"""
        if not self.current_table:
            return
        
        try:
            self.db.connect()
            
            # Получаем структуру таблицы
            self.current_structure = self.db.get_table_structure(self.current_table)
            
            # Получаем данные с учетом пагинации и фильтров
            order_by = None
            if self.sort_column is not None:
                # Проверяем, что sort_column существует в структуре таблицы
                column_exists = any(col['Field'] == self.sort_column for col in self.current_structure)
                if column_exists:
                    direction = 'ASC' if self.sort_order == Qt.SortOrder.AscendingOrder else 'DESC'
                    order_by = f"{self.sort_column} {direction}"
                else:
                    # Если столбец не найден, сбрасываем сортировку
                    self.sort_column = None
            
            self.current_data = self.db.get_table_data(
                self.current_table,
                limit=self.page_size,
                offset=self.current_page * self.page_size,
                order_by=order_by,
                filters=self.filters if self.filters else None
            )
            
            # Получаем общее количество записей
            total_count = self.db.get_table_count(self.current_table, self.filters if self.filters else None)
            
            self.db.disconnect()
            
            # Отображаем данные
            self.display_data()
            
            # Обновляем информацию о пагинации
            self.update_pagination_info(total_count)
            
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Не удалось загрузить данные: {e}')
    
    def display_data(self):
        """Отобразить данные в таблице"""
        if not self.current_data or not self.current_structure:
            self.data_table.setRowCount(0)
            self.data_table.setColumnCount(0)
            return
        
        # Устанавливаем количество строк и столбцов
        self.data_table.setRowCount(len(self.current_data))
        self.data_table.setColumnCount(len(self.current_structure))
        
        # Устанавливаем заголовки с переводом на русский
        headers = []
        for col in self.current_structure:
            col_name = col['Field']
            russian_name = get_column_translation(self.current_table, col_name)
            headers.append(russian_name)
        
        self.data_table.setHorizontalHeaderLabels(headers)
        
        # Заполняем данные
        for row_idx, row_data in enumerate(self.current_data):
            for col_idx, col_info in enumerate(self.current_structure):
                col_name = col_info['Field']
                value = row_data.get(col_name, '')
                
                item = QTableWidgetItem(str(value) if value is not None else '')
                item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)  # Только для чтения
                
                self.data_table.setItem(row_idx, col_idx, item)
    
    def update_pagination_info(self, total_count):
        """Обновить информацию о пагинации"""
        total_pages = (total_count + self.page_size - 1) // self.page_size
        current_page = self.current_page + 1
        
        self.info_label.setText(f'Записей: {total_count}')
        self.page_label.setText(f'Страница: {current_page} из {total_pages}')
        
        self.prev_btn.setEnabled(self.current_page > 0)
        self.next_btn.setEnabled(current_page < total_pages)
    
    def previous_page(self):
        """Предыдущая страница"""
        if self.current_page > 0:
            self.current_page -= 1
            self.load_table_data()
    
    def next_page(self):
        """Следующая страница"""
        self.current_page += 1
        self.load_table_data()
    
    def on_header_clicked(self, logical_index):
        """Обработка клика по заголовку для сортировки"""
        # Проверяем, что индекс в пределах структуры
        if logical_index < 0 or logical_index >= len(self.current_structure):
            return
        
        # Получаем английское имя колонки из структуры таблицы (Field содержит имя столбца в БД)
        col_name = self.current_structure[logical_index]['Field']
        
        # Проверяем, что столбец существует в структуре таблицы
        if not col_name:
            return
        
        if self.sort_column == col_name:
            # Меняем направление сортировки
            self.sort_order = Qt.SortOrder.DescendingOrder if self.sort_order == Qt.SortOrder.AscendingOrder else Qt.SortOrder.AscendingOrder
        else:
            self.sort_column = col_name
            self.sort_order = Qt.SortOrder.AscendingOrder
        
        self.load_table_data()
    
    def perform_search(self):
        """Выполнить поиск"""
        search_term = self.search_input.text().strip()
        
        if not search_term:
            self.clear_search()
            return
        
        if not self.current_table:
            return
        
        try:
            self.db.connect()
            results = self.db.search_in_table(self.current_table, search_term)
            self.db.disconnect()
            
            if results:
                self.current_data = results
                self.display_data()
                self.info_label.setText(f'Найдено записей: {len(results)}')
            else:
                QMessageBox.information(self, 'Поиск', 'Ничего не найдено')
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка поиска: {e}')
    
    def clear_search(self):
        """Очистить поиск"""
        self.search_input.clear()
        self.filters = {}
        self.current_page = 0
        self.load_table_data()
    
    def refresh_data(self):
        """Обновить данные"""
        self.load_table_data()
    
    def add_row(self):
        """Добавить новую строку"""
        if not self.current_table:
            return
        
        if not self.user_manager.can_access_table(self.current_table, 'insert'):
            QMessageBox.warning(self, 'Доступ запрещен', 'У вас нет прав для добавления записей в эту таблицу')
            return
        
        # Специальная обработка для таблицы order_information
        if self.current_table == 'order_information':
            dialog = AddOrderDialog(self.db, self)
        else:
            dialog = AddRowDialog(self.current_structure, self)
        
        if dialog.exec() == QDialog.DialogCode.Accepted:
            data = dialog.get_data()
            
            if data:
                try:
                    self.db.connect()
                    
                    # Для order_information нужно сначала создать клиента
                    if self.current_table == 'order_information':
                        # Генерируем новый ID для клиента
                        query = "SELECT MAX(id) as max_id FROM customers"
                        result = self.db.execute_query(query)
                        new_customer_id = (result[0]['max_id'] or 0) + 1
                        
                        # Создаем нового клиента с минимальными данными
                        customer_data = {
                            'id': str(new_customer_id),
                            'name': f'Клиент #{new_customer_id}',
                            'phone': '+70000000000',
                            'company_name': 'Не указано'
                        }
                        
                        # Вставляем клиента
                        customer_success = self.db.insert_row('customers', customer_data)
                        
                        if not customer_success:
                            self.db.disconnect()
                            QMessageBox.critical(self, 'Ошибка', 'Не удалось создать клиента')
                            return
                        
                        # Добавляем customers_id в данные заказа
                        data['customers_id'] = str(new_customer_id)
                    
                    success = self.db.insert_row(self.current_table, data)
                    self.db.disconnect()
                    
                    if success:
                        if self.current_table == 'order_information':
                            QMessageBox.information(
                                self,
                                'Успех',
                                f'Заказ успешно создан!\n\n'
                                f'ID клиента: {new_customer_id}\n'
                                f'Город доставки: {dialog.city_combo.currentText()}\n\n'
                                f'Отчет о доставке будет автоматически сгенерирован.\n'
                                f'Вы можете просмотреть его в разделе "Отчеты".'
                            )
                        else:
                            QMessageBox.information(self, 'Успех', 'Запись успешно добавлена')
                        self.refresh_data()
                    else:
                        QMessageBox.critical(self, 'Ошибка', 'Не удалось добавить запись')
                except Exception as e:
                    QMessageBox.critical(self, 'Ошибка', f'Ошибка добавления записи: {e}')
                    self.db.disconnect()
    
    def edit_row(self):
        """Редактировать выбранную строку"""
        if not self.current_table:
            return
        
        if not self.user_manager.can_access_table(self.current_table, 'update'):
            QMessageBox.warning(self, 'Доступ запрещен', 'У вас нет прав для редактирования записей в этой таблице')
            return
        
        selected_rows = self.data_table.selectedItems()
        if not selected_rows:
            QMessageBox.warning(self, 'Предупреждение', 'Выберите строку для редактирования')
            return
        
        row_idx = self.data_table.currentRow()
        row_data = self.current_data[row_idx]
        
        dialog = EditRowDialog(self.current_structure, row_data, self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            updated_data = dialog.get_data()
            
            if updated_data:
                # Находим PRIMARY KEY для условия WHERE
                pk_column = None
                pk_value = None
                for col in self.current_structure:
                    if col['Key'] == 'PRI':
                        pk_column = col['Field']
                        pk_value = row_data[pk_column]
                        break
                
                if pk_column and pk_value:
                    try:
                        self.db.connect()
                        condition = f"{pk_column} = {pk_value}"
                        success = self.db.update_row(self.current_table, updated_data, condition)
                        self.db.disconnect()
                        
                        if success:
                            QMessageBox.information(self, 'Успех', 'Запись успешно обновлена')
                            self.refresh_data()
                        else:
                            QMessageBox.critical(self, 'Ошибка', 'Не удалось обновить запись')
                    except Exception as e:
                        QMessageBox.critical(self, 'Ошибка', f'Ошибка обновления записи: {e}')
                else:
                    QMessageBox.warning(self, 'Ошибка', 'Не удалось определить PRIMARY KEY')
    
    def delete_row(self):
        """Удалить выбранную строку"""
        if not self.current_table:
            return
        
        if not self.user_manager.can_access_table(self.current_table, 'delete'):
            QMessageBox.warning(self, 'Доступ запрещен', 'У вас нет прав для удаления записей из этой таблицы')
            return
        
        selected_rows = self.data_table.selectedItems()
        if not selected_rows:
            QMessageBox.warning(self, 'Предупреждение', 'Выберите строку для удаления')
            return
        
        reply = QMessageBox.question(
            self,
            'Подтверждение',
            'Вы уверены, что хотите удалить эту запись?',
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            row_idx = self.data_table.currentRow()
            row_data = self.current_data[row_idx]
            
            # Находим PRIMARY KEY
            pk_column = None
            pk_value = None
            for col in self.current_structure:
                if col['Key'] == 'PRI':
                    pk_column = col['Field']
                    pk_value = row_data[pk_column]
                    break
            
            if pk_column and pk_value:
                try:
                    self.db.connect()
                    condition = f"{pk_column} = {pk_value}"
                    success = self.db.delete_row(self.current_table, condition)
                    self.db.disconnect()
                    
                    if success:
                        QMessageBox.information(self, 'Успех', 'Запись успешно удалена')
                        self.refresh_data()
                    else:
                        QMessageBox.critical(self, 'Ошибка', 'Не удалось удалить запись')
                except Exception as e:
                    QMessageBox.critical(self, 'Ошибка', f'Ошибка удаления записи: {e}')
    
    def add_column(self):
        """Добавить новый столбец"""
        if not self.current_table:
            QMessageBox.warning(self, 'Предупреждение', 'Выберите таблицу')
            return
        
        if not self.user_manager.has_permission('add_column'):
            QMessageBox.warning(self, 'Доступ запрещен', 'У вас нет прав для добавления столбцов')
            return
        
        dialog = AddColumnDialog(self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            column_name, column_type, position = dialog.get_column_definition()
            
            if column_name and column_type:
                try:
                    self.db.connect()
                    
                    # Формируем SQL запрос с учетом позиции
                    query = f"ALTER TABLE {self.current_table} ADD COLUMN {column_name} {column_type}"
                    if position:
                        query += f" {position}"
                    
                    success = self.db.execute_update(query)
                    self.db.disconnect()
                    
                    if success:
                        QMessageBox.information(
                            self,
                            'Успех',
                            f'Столбец "{column_name}" успешно добавлен в таблицу "{self.current_table}"'
                        )
                        self.refresh_data()
                    else:
                        QMessageBox.critical(self, 'Ошибка', 'Не удалось добавить столбец')
                except Exception as e:
                    QMessageBox.critical(self, 'Ошибка', f'Ошибка добавления столбца: {e}')
    
    def create_table(self):
        """Создать новую таблицу"""
        if not self.user_manager.has_permission('create_table'):
            QMessageBox.warning(self, 'Доступ запрещен', 'У вас нет прав для создания таблиц')
            return
        
        dialog = CreateTableDialog(self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            table_name, columns = dialog.get_table_definition()
            
            if table_name and columns:
                try:
                    self.db.connect()
                    success = self.db.create_table(table_name, columns)
                    self.db.disconnect()
                    
                    if success:
                        QMessageBox.information(
                            self,
                            'Успех',
                            f'Таблица "{table_name}" успешно создана!\n'
                            f'Столбцов: {len(columns)}'
                        )
                        self.load_tables()
                        # Автоматически выбираем новую таблицу
                        index = self.table_combo.findText(table_name)
                        if index >= 0:
                            self.table_combo.setCurrentIndex(index)
                    else:
                        QMessageBox.critical(self, 'Ошибка', 'Не удалось создать таблицу')
                except Exception as e:
                    QMessageBox.critical(self, 'Ошибка', f'Ошибка создания таблицы: {e}')
    
    def drop_table(self):
        """Удалить таблицу"""
        if not self.current_table:
            return
        
        reply = QMessageBox.question(
            self,
            'Подтверждение',
            f'Вы уверены, что хотите удалить таблицу "{self.current_table}"?\n'
            'Это действие необратимо!',
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            try:
                self.db.connect()
                success = self.db.drop_table(self.current_table)
                self.db.disconnect()
                
                if success:
                    QMessageBox.information(self, 'Успех', 'Таблица успешно удалена')
                    self.load_tables()
                else:
                    QMessageBox.critical(self, 'Ошибка', 'Не удалось удалить таблицу')
            except Exception as e:
                QMessageBox.critical(self, 'Ошибка', f'Ошибка удаления таблицы: {e}')
    
    def show_context_menu(self, position):
        """Показать контекстное меню"""
        menu = QMenu()
        
        if self.user_manager.has_permission('update'):
            edit_action = QAction('Редактировать', self)
            edit_action.triggered.connect(self.edit_row)
            menu.addAction(edit_action)
        
        if self.user_manager.has_permission('delete'):
            delete_action = QAction('Удалить', self)
            delete_action.triggered.connect(self.delete_row)
            menu.addAction(delete_action)
        
        menu.addSeparator()
        
        refresh_action = QAction('🔄 Обновить', self)
        refresh_action.triggered.connect(self.refresh_data)
        menu.addAction(refresh_action)
        
        menu.exec(self.data_table.viewport().mapToGlobal(position))