"""
Виджет расширенного поиска
"""
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QTableWidget, QTableWidgetItem,
                             QComboBox, QLineEdit, QMessageBox, QGroupBox,
                             QCheckBox, QHeaderView, QScrollArea)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont


class AdvancedSearchWidget(QWidget):
    """Виджет расширенного поиска по базе данных"""
    
    def __init__(self, db_connection, user_manager):
        super().__init__()
        self.db = db_connection
        self.user_manager = user_manager
        self.filter_widgets = []
        self.init_ui()
        self.load_tables()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        
        # Заголовок
        title = QLabel('Расширенный поиск')
        title.setFont(QFont('Arial', 18, QFont.Weight.Bold))
        title.setStyleSheet('color: #1f4788;')
        layout.addWidget(title)
        
        # Описание
        desc = QLabel('Поиск данных с использованием множественных фильтров и условий')
        desc.setStyleSheet('color: #666; margin-bottom: 10px;')
        layout.addWidget(desc)
        
        # Группа: Параметры поиска
        search_params_group = QGroupBox('Параметры поиска')
        search_params_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 2px solid #1f4788;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
        """)
        
        search_params_layout = QVBoxLayout()
        
        # Выбор таблицы
        table_layout = QHBoxLayout()
        table_layout.addWidget(QLabel('Таблица:'))
        self.table_combo = QComboBox()
        self.table_combo.setMinimumWidth(300)
        self.table_combo.currentTextChanged.connect(self.on_table_changed)
        table_layout.addWidget(self.table_combo)
        table_layout.addStretch()
        search_params_layout.addLayout(table_layout)
        
        search_params_group.setLayout(search_params_layout)
        layout.addWidget(search_params_group)
        
        # Группа: Расширенный поиск (всегда видна)
        self.advanced_search_group = QGroupBox('Фильтры поиска')
        self.advanced_search_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 2px solid #1f4788;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
        """)
        
        advanced_layout = QVBoxLayout()
        
        # Контейнер для фильтров
        self.filters_container = QWidget()
        self.filters_layout = QVBoxLayout()
        self.filters_layout.setSpacing(10)
        self.filters_container.setLayout(self.filters_layout)
        
        scroll_area = QScrollArea()
        scroll_area.setWidget(self.filters_container)
        scroll_area.setWidgetResizable(True)
        scroll_area.setMaximumHeight(200)
        advanced_layout.addWidget(scroll_area)
        
        # Кнопки управления фильтрами
        filter_buttons_layout = QHBoxLayout()
        
        add_filter_btn = QPushButton('➕ Добавить фильтр')
        add_filter_btn.clicked.connect(self.add_filter)
        filter_buttons_layout.addWidget(add_filter_btn)
        
        clear_filters_btn = QPushButton('Очистить фильтры')
        clear_filters_btn.clicked.connect(self.clear_filters)
        filter_buttons_layout.addWidget(clear_filters_btn)
        
        filter_buttons_layout.addStretch()
        
        advanced_layout.addLayout(filter_buttons_layout)
        
        self.advanced_search_group.setLayout(advanced_layout)
        layout.addWidget(self.advanced_search_group)
        
        # Кнопки действий
        action_layout = QHBoxLayout()
        
        search_btn = QPushButton('Выполнить поиск')
        search_btn.clicked.connect(self.perform_search)
        search_btn.setStyleSheet("""
            QPushButton {
                background-color: #007bff;
                color: white;
                padding: 12px 24px;
                border: none;
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #0056b3;
            }
        """)
        action_layout.addWidget(search_btn)
        
        clear_btn = QPushButton('🔄 Очистить результаты')
        clear_btn.clicked.connect(self.clear_results)
        action_layout.addWidget(clear_btn)
        
        action_layout.addStretch()
        
        layout.addLayout(action_layout)
        
        # Результаты поиска
        results_label = QLabel('Результаты поиска:')
        results_label.setFont(QFont('Arial', 12, QFont.Weight.Bold))
        layout.addWidget(results_label)
        
        self.results_table = QTableWidget()
        self.results_table.setAlternatingRowColors(True)
        self.results_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.results_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Interactive)
        self.results_table.horizontalHeader().setStretchLastSection(True)
        
        self.results_table.setStyleSheet("""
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
        
        layout.addWidget(self.results_table)
        
        # Информация о результатах
        self.results_info = QLabel('Результатов: 0')
        self.results_info.setStyleSheet('color: #666; font-style: italic;')
        layout.addWidget(self.results_info)
        
        self.setLayout(layout)
    
    def load_tables(self):
        """Загрузить список таблиц"""
        try:
            self.db.connect()
            tables = self.db.get_tables()
            
            # Фильтруем таблицы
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
        """Обработка изменения таблицы"""
        if table_name:
            self.clear_filters()
            self.clear_results()
    
    
    def add_filter(self):
        """Добавить новый фильтр"""
        table_name = self.table_combo.currentText()
        if not table_name:
            QMessageBox.warning(self, 'Предупреждение', 'Выберите таблицу')
            return
        
        try:
            self.db.connect()
            structure = self.db.get_table_structure(table_name)
            self.db.disconnect()
            
            # Создаем виджет фильтра
            filter_widget = QWidget()
            filter_layout = QHBoxLayout()
            filter_layout.setContentsMargins(0, 0, 0, 0)
            
            # Выбор столбца
            column_combo = QComboBox()
            column_combo.addItems([col['Field'] for col in structure])
            filter_layout.addWidget(column_combo)
            
            # Оператор
            operator_combo = QComboBox()
            operator_combo.addItems(['содержит', 'равно', 'начинается с', 'заканчивается на'])
            filter_layout.addWidget(operator_combo)
            
            # Значение
            value_input = QLineEdit()
            value_input.setPlaceholderText('Значение...')
            filter_layout.addWidget(value_input)
            
            # Кнопка удаления
            remove_btn = QPushButton('✖')
            remove_btn.setMaximumWidth(30)
            remove_btn.clicked.connect(lambda: self.remove_filter(filter_widget))
            filter_layout.addWidget(remove_btn)
            
            filter_widget.setLayout(filter_layout)
            self.filters_layout.addWidget(filter_widget)
            self.filter_widgets.append({
                'widget': filter_widget,
                'column': column_combo,
                'operator': operator_combo,
                'value': value_input
            })
            
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Не удалось добавить фильтр: {e}')
    
    def remove_filter(self, filter_widget):
        """Удалить фильтр"""
        self.filter_widgets = [f for f in self.filter_widgets if f['widget'] != filter_widget]
        filter_widget.deleteLater()
    
    def clear_filters(self):
        """Очистить все фильтры"""
        for filter_data in self.filter_widgets:
            filter_data['widget'].deleteLater()
        self.filter_widgets.clear()
    
    def perform_search(self):
        """Выполнить поиск"""
        table_name = self.table_combo.currentText()
        if not table_name:
            QMessageBox.warning(self, 'Предупреждение', 'Выберите таблицу')
            return
        
        try:
            self.db.connect()
            
            # Расширенный поиск
            if not self.filter_widgets:
                QMessageBox.warning(self, 'Предупреждение', 'Добавьте хотя бы один фильтр')
                return
            
            # Строим WHERE условия для точного поиска
            where_conditions = []
            params = []
            
            for filter_data in self.filter_widgets:
                column = filter_data['column'].currentText()
                operator = filter_data['operator'].currentText()
                value = filter_data['value'].text().strip()
                
                if value:
                    if operator == 'содержит':
                        where_conditions.append(f"{column} LIKE %s")
                        params.append(f"%{value}%")
                    elif operator == 'равно':
                        # Точное совпадение
                        where_conditions.append(f"{column} = %s")
                        params.append(value)
                    elif operator == 'начинается с':
                        where_conditions.append(f"{column} LIKE %s")
                        params.append(f"{value}%")
                    elif operator == 'заканчивается на':
                        where_conditions.append(f"{column} LIKE %s")
                        params.append(f"%{value}")
            
            if not where_conditions:
                QMessageBox.warning(self, 'Предупреждение', 'Заполните значения фильтров')
                return
            
            # Выполняем запрос с точными условиями
            query = f"SELECT * FROM {table_name} WHERE {' AND '.join(where_conditions)}"
            results = self.db.execute_query(query, tuple(params))
            
            self.db.disconnect()
            
            # Отображаем результаты
            self.display_results(results, table_name)
            
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка поиска: {e}')
            self.db.disconnect()
    
    def display_results(self, results, table_name):
        """Отобразить результаты поиска"""
        if not results:
            self.results_table.setRowCount(0)
            self.results_table.setColumnCount(0)
            self.results_info.setText('Результатов: 0')
            QMessageBox.information(self, 'Поиск', 'Ничего не найдено')
            return
        
        try:
            self.db.connect()
            structure = self.db.get_table_structure(table_name)
            self.db.disconnect()
            
            # Устанавливаем количество строк и столбцов
            self.results_table.setRowCount(len(results))
            self.results_table.setColumnCount(len(structure))
            
            # Устанавливаем заголовки
            headers = [col['Field'] for col in structure]
            self.results_table.setHorizontalHeaderLabels(headers)
            
            # Заполняем данные
            for row_idx, row_data in enumerate(results):
                for col_idx, col_info in enumerate(structure):
                    col_name = col_info['Field']
                    value = row_data.get(col_name, '')
                    
                    item = QTableWidgetItem(str(value) if value is not None else '')
                    item.setFlags(item.flags() & ~Qt.ItemFlag.ItemIsEditable)
                    
                    self.results_table.setItem(row_idx, col_idx, item)
            
            self.results_info.setText(f'Результатов: {len(results)}')
            
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка отображения результатов: {e}')
    
    def clear_results(self):
        """Очистить результаты"""
        self.results_table.setRowCount(0)
        self.results_table.setColumnCount(0)
        self.results_info.setText('Результатов: 0')