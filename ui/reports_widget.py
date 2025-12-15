"""
Виджет для генерации отчетов
"""
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, 
                             QPushButton, QComboBox, QMessageBox, QGroupBox,
                             QRadioButton, QButtonGroup, QLineEdit, QTextEdit,
                             QFileDialog, QProgressBar)
from PyQt6.QtCore import Qt, QThread, pyqtSignal
from PyQt6.QtGui import QFont
from utils.report_generator import ReportGenerator
from datetime import datetime
import os


class ReportGeneratorThread(QThread):
    """Поток для генерации отчетов"""
    
    finished = pyqtSignal(str)
    error = pyqtSignal(str)
    
    def __init__(self, generator, report_type, params):
        super().__init__()
        self.generator = generator
        self.report_type = report_type
        self.params = params
    
    def run(self):
        """Выполнить генерацию отчета"""
        try:
            if self.report_type == 'table':
                filepath = self.generator.export_to_excel(
                    self.params['data'],
                    self.params['columns'],
                    self.params['filename']
                )
            elif self.report_type == 'pdf':
                filepath = self.generator.export_to_pdf(
                    self.params['data'],
                    self.params['columns'],
                    self.params['filename'],
                    self.params.get('title', 'Отчет')
                )
            elif self.report_type == 'csv':
                filepath = self.generator.export_to_csv(
                    self.params['data'],
                    self.params['columns'],
                    self.params['filename']
                )
            elif self.report_type == 'statistics':
                stats = self.params['stats']
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                filename = f"statistics_report_{timestamp}.xlsx"
                filepath = self.generator.export_to_excel(
                    stats,
                    ['Таблица', 'Количество записей', 'Количество столбцов'],
                    filename
                )
            else:
                self.error.emit('Неизвестный тип отчета')
                return
            
            if filepath:
                self.finished.emit(filepath)
            else:
                self.error.emit('Не удалось создать отчет')
        except Exception as e:
            self.error.emit(str(e))


class ReportsWidget(QWidget):
    """Виджет для генерации отчетов"""
    
    def __init__(self, db_connection, user_manager):
        super().__init__()
        self.db = db_connection
        self.user_manager = user_manager
        self.report_generator = ReportGenerator()
        self.init_ui()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(20)
        
        # Заголовок
        title = QLabel('Генерация отчетов')
        title.setFont(QFont('Arial', 18, QFont.Weight.Bold))
        title.setStyleSheet('color: #1f4788;')
        layout.addWidget(title)
        
        # Описание
        desc = QLabel('Создание отчетов в различных форматах на основе данных из базы')
        desc.setStyleSheet('color: #666; margin-bottom: 10px;')
        layout.addWidget(desc)
        
        # Группа: Тип отчета
        report_type_group = QGroupBox('Тип отчета')
        report_type_group.setStyleSheet("""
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
        
        report_type_layout = QVBoxLayout()
        
        self.report_type_group = QButtonGroup()
        
        self.table_report_radio = QRadioButton('Отчет по таблице')
        self.table_report_radio.setChecked(True)
        self.table_report_radio.toggled.connect(self.on_report_type_changed)
        self.report_type_group.addButton(self.table_report_radio, 1)
        report_type_layout.addWidget(self.table_report_radio)
        
        self.custom_report_radio = QRadioButton('Пользовательский SQL-запрос')
        self.custom_report_radio.toggled.connect(self.on_report_type_changed)
        self.report_type_group.addButton(self.custom_report_radio, 3)
        report_type_layout.addWidget(self.custom_report_radio)
        
        self.delivery_report_radio = QRadioButton('Отчет о доставке заказа')
        self.delivery_report_radio.toggled.connect(self.on_report_type_changed)
        self.report_type_group.addButton(self.delivery_report_radio, 4)
        report_type_layout.addWidget(self.delivery_report_radio)
        
        report_type_group.setLayout(report_type_layout)
        layout.addWidget(report_type_group)
        
        # Группа: Параметры отчета
        params_group = QGroupBox('Параметры отчета')
        params_group.setStyleSheet("""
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
        
        params_layout = QVBoxLayout()
        
        # Выбор таблицы
        table_layout = QHBoxLayout()
        table_layout.addWidget(QLabel('Таблица:'))
        self.table_combo = QComboBox()
        self.table_combo.setMinimumWidth(300)
        table_layout.addWidget(self.table_combo)
        table_layout.addStretch()
        params_layout.addLayout(table_layout)
        
        # Поле для SQL-запроса
        self.sql_label = QLabel('SQL-запрос:')
        self.sql_label.setVisible(False)
        params_layout.addWidget(self.sql_label)
        
        self.sql_input = QTextEdit()
        self.sql_input.setPlaceholderText('Введите SQL-запрос...\nПример: SELECT * FROM customers WHERE id > 10')
        self.sql_input.setMaximumHeight(100)
        self.sql_input.setVisible(False)
        params_layout.addWidget(self.sql_input)
        
        # Поле для ID заказа
        order_layout = QHBoxLayout()
        self.order_label = QLabel('ID заказа:')
        self.order_label.setVisible(False)
        order_layout.addWidget(self.order_label)
        
        self.order_input = QLineEdit()
        self.order_input.setPlaceholderText('Введите ID заказа')
        self.order_input.setMaximumWidth(200)
        self.order_input.setVisible(False)
        order_layout.addWidget(self.order_input)
        order_layout.addStretch()
        params_layout.addLayout(order_layout)
        
        params_group.setLayout(params_layout)
        layout.addWidget(params_group)
        
        # Группа: Формат экспорта
        format_group = QGroupBox('Формат экспорта')
        format_group.setStyleSheet("""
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
        
        format_layout = QHBoxLayout()
        
        self.format_group = QButtonGroup()
        
        self.excel_radio = QRadioButton('Excel (.xlsx)')
        self.excel_radio.setChecked(True)
        self.format_group.addButton(self.excel_radio, 1)
        format_layout.addWidget(self.excel_radio)
        
        self.pdf_radio = QRadioButton('PDF (.pdf)')
        self.format_group.addButton(self.pdf_radio, 2)
        format_layout.addWidget(self.pdf_radio)
        
        self.csv_radio = QRadioButton('CSV (.csv)')
        self.format_group.addButton(self.csv_radio, 3)
        format_layout.addWidget(self.csv_radio)
        
        format_layout.addStretch()
        
        format_group.setLayout(format_layout)
        layout.addWidget(format_group)
        
        # Прогресс-бар
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 2px solid #1f4788;
                border-radius: 5px;
                text-align: center;
                height: 25px;
            }
            QProgressBar::chunk {
                background-color: #1f4788;
            }
        """)
        layout.addWidget(self.progress_bar)
        
        # Кнопка генерации
        generate_btn = QPushButton('Сгенерировать отчет')
        generate_btn.clicked.connect(self.generate_report)
        generate_btn.setStyleSheet("""
            QPushButton {
                background-color: #28a745;
                color: white;
                padding: 15px;
                border: none;
                border-radius: 5px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #218838;
            }
            QPushButton:pressed {
                background-color: #1e7e34;
            }
        """)
        layout.addWidget(generate_btn)
        
        # Информация
        info_label = QLabel(
            'ℹ️ Отчеты сохраняются в папку "reports" в директории приложения'
        )
        info_label.setStyleSheet("""
            background-color: #e7f3ff;
            padding: 10px;
            border-radius: 5px;
            border: 1px solid #b3d9ff;
            color: #004085;
        """)
        layout.addWidget(info_label)
        
        layout.addStretch()
        
        self.setLayout(layout)
        
        # Загружаем список таблиц
        self.load_tables()
    
    def load_tables(self):
        """Загрузить список таблиц"""
        try:
            self.db.connect()
            tables = self.db.get_tables()
            
            # Фильтруем таблицы
            filtered_tables = [t for t in tables if t != 'app_users']
            
            self.table_combo.clear()
            self.table_combo.addItems(filtered_tables)
            
            self.db.disconnect()
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Не удалось загрузить список таблиц: {e}')
    
    def on_report_type_changed(self):
        """Обработка изменения типа отчета"""
        report_type = self.report_type_group.checkedId()
        
        # Скрываем все специфичные поля
        self.table_combo.setVisible(False)
        self.sql_label.setVisible(False)
        self.sql_input.setVisible(False)
        self.order_label.setVisible(False)
        self.order_input.setVisible(False)
        
        # Показываем нужные поля
        if report_type == 1:  # Отчет по таблице
            self.table_combo.setVisible(True)
        elif report_type == 3:  # Пользовательский SQL
            self.sql_label.setVisible(True)
            self.sql_input.setVisible(True)
        elif report_type == 4:  # Отчет о доставке
            self.order_label.setVisible(True)
            self.order_input.setVisible(True)
            # Для отчета о доставке используем PDF
            self.pdf_radio.setChecked(True)
        
        # Всегда разрешаем все форматы
        self.excel_radio.setEnabled(True)
        self.csv_radio.setEnabled(True)
        self.pdf_radio.setEnabled(True)
    
    def generate_report(self):
        """Сгенерировать отчет"""
        report_type = self.report_type_group.checkedId()
        export_format = self.format_group.checkedId()
        
        try:
            self.db.connect()
            
            if report_type == 1:  # Отчет по таблице
                table_name = self.table_combo.currentText()
                if not table_name:
                    QMessageBox.warning(self, 'Предупреждение', 'Выберите таблицу')
                    return
                
                data = self.db.get_table_data(table_name)
                if not data:
                    QMessageBox.warning(self, 'Предупреждение', 'Таблица пуста')
                    return
                
                structure = self.db.get_table_structure(table_name)
                columns = [col['Field'] for col in structure]
                
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                
                if export_format == 1:  # Excel
                    filename = f"{table_name}_report_{timestamp}.xlsx"
                    filepath = self.report_generator.export_to_excel(data, columns, filename)
                elif export_format == 2:  # PDF
                    filename = f"{table_name}_report_{timestamp}.pdf"
                    filepath = self.report_generator.export_to_pdf(
                        data, columns, filename, 
                        title=f"Отчет по таблице {table_name}"
                    )
                else:  # CSV
                    filename = f"{table_name}_report_{timestamp}.csv"
                    filepath = self.report_generator.export_to_csv(data, columns, filename)
                
                if filepath:
                    QMessageBox.information(
                        self, 'Успех', 
                        f'Отчет успешно создан:\n{filepath}'
                    )
                    # Открываем папку с отчетом
                    os.system(f'open "{os.path.dirname(filepath)}"' if os.name != 'nt' else f'explorer "{os.path.dirname(filepath)}"')
                else:
                    QMessageBox.critical(self, 'Ошибка', 'Не удалось создать отчет')
            
            elif report_type == 3:  # Пользовательский SQL
                query = self.sql_input.toPlainText().strip()
                if not query:
                    QMessageBox.warning(self, 'Предупреждение', 'Введите SQL-запрос')
                    return
                
                filepath = self.report_generator.generate_custom_report(
                    self.db, query, 
                    title="Пользовательский отчет"
                )
                
                if filepath:
                    QMessageBox.information(
                        self, 'Успех', 
                        f'Отчет успешно создан:\n{filepath}'
                    )
                    os.system(f'open "{os.path.dirname(filepath)}"' if os.name != 'nt' else f'explorer "{os.path.dirname(filepath)}"')
                else:
                    QMessageBox.critical(self, 'Ошибка', 'Не удалось создать отчет')
            
            elif report_type == 4:  # Отчет о доставке
                order_id = self.order_input.text().strip()
                if not order_id:
                    QMessageBox.warning(self, 'Предупреждение', 'Введите ID заказа')
                    return
                
                try:
                    order_id = int(order_id)
                except ValueError:
                    QMessageBox.warning(self, 'Ошибка', 'ID заказа должен быть числом')
                    return
                
                filepath = self.report_generator.generate_delivery_report(self.db, order_id)
                
                if filepath:
                    QMessageBox.information(
                        self, 'Успех', 
                        f'Отчет о доставке успешно создан:\n{filepath}'
                    )
                    os.system(f'open "{os.path.dirname(filepath)}"' if os.name != 'nt' else f'explorer "{os.path.dirname(filepath)}"')
                else:
                    QMessageBox.critical(self, 'Ошибка', 'Не удалось создать отчет о доставке')
            
            self.db.disconnect()
            
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка генерации отчета: {e}')
            self.db.disconnect()