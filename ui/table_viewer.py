"""
Виджет для просмотра и редактирования таблиц
"""
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QTableWidget, QTableWidgetItem, 
                             QComboBox, QLineEdit, QMessageBox, QDialog,
                             QFormLayout, QDialogButtonBox, QHeaderView, QMenu)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QColor, QAction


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
                direction = 'ASC' if self.sort_order == Qt.SortOrder.AscendingOrder else 'DESC'
                order_by = f"{self.sort_column} {direction}"
            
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
        
        # Устанавливаем заголовки
        headers = [col['Field'] for col in self.current_structure]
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
        col_name = self.current_structure[logical_index]['Field']
        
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
        
        dialog = AddRowDialog(self.current_structure, self)
        if dialog.exec() == QDialog.DialogCode.Accepted:
            data = dialog.get_data()
            
            if data:
                try:
                    self.db.connect()
                    success = self.db.insert_row(self.current_table, data)
                    self.db.disconnect()
                    
                    if success:
                        QMessageBox.information(self, 'Успех', 'Запись успешно добавлена')
                        self.refresh_data()
                    else:
                        QMessageBox.critical(self, 'Ошибка', 'Не удалось добавить запись')
                except Exception as e:
                    QMessageBox.critical(self, 'Ошибка', f'Ошибка добавления записи: {e}')
    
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
        # Реализация добавления столбца
        QMessageBox.information(self, 'Информация', 'Функция добавления столбца в разработке')
    
    def create_table(self):
        """Создать новую таблицу"""
        # Реализация создания таблицы
        QMessageBox.information(self, 'Информация', 'Функция создания таблицы в разработке')
    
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