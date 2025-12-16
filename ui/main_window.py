"""
Главное окно приложения
"""
from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QPushButton, QTableWidget, QTableWidgetItem,
                             QTabWidget, QMessageBox, QFrame, QScrollArea, QGridLayout)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont, QColor, QPainter
from PyQt6.QtCharts import (QChart, QChartView, QPieSeries, QBarSeries, QBarSet,
                            QBarCategoryAxis, QValueAxis, QLineSeries)
from datetime import datetime
from database.db_connection import DatabaseConnection
from ui.table_viewer import TableViewer
from ui.user_management import UserManagementWidget
from ui.reports_widget import ReportsWidget
from ui.advanced_search import AdvancedSearchWidget


class OrderFormWidget(QWidget):
    """Виджет формы заказа для пользователя"""
    
    def __init__(self, db_connection, user_manager):
        super().__init__()
        self.db = db_connection
        self.user_manager = user_manager
        # Импортируем необходимые классы
        from PyQt6.QtWidgets import QLineEdit, QDateEdit, QTextEdit, QComboBox
        from PyQt6.QtCore import QDate
        self.QLineEdit = QLineEdit
        self.QDateEdit = QDateEdit
        self.QTextEdit = QTextEdit
        self.QComboBox = QComboBox
        self.QDate = QDate
        self.init_ui()
    
    def init_ui(self):
        """Инициализация интерфейса формы заказа"""
        from PyQt6.QtWidgets import QMessageBox
        from utils.report_generator import ReportGenerator
        
        # Создаем область прокрутки
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setStyleSheet("QScrollArea { border: none; background-color: #f5f5f5; }")
        
        content_widget = QWidget()
        content_widget.setStyleSheet("background-color: #f5f5f5;")
        
        layout = QVBoxLayout()
        layout.setSpacing(25)
        layout.setContentsMargins(30, 30, 30, 30)
        
        # Заголовок с описанием
        title_container = QWidget()
        title_container.setStyleSheet("background-color: transparent;")
        title_layout = QVBoxLayout()
        title_layout.setSpacing(8)
        
        title = QLabel('Создание нового заказа')
        title.setFont(QFont('Arial', 24, QFont.Weight.Bold))
        title.setStyleSheet('color: #1f4788; background-color: transparent;')
        title_layout.addWidget(title)
        
        subtitle = QLabel('Заполните форму для создания заказа. Поля, отмеченные *, обязательны для заполнения.')
        subtitle.setFont(QFont('Arial', 11))
        subtitle.setStyleSheet('color: #666666; background-color: transparent;')
        title_layout.addWidget(subtitle)
        
        title_container.setLayout(title_layout)
        layout.addWidget(title_container)
        
        # Секция 1: Информация о клиенте
        client_section = self.create_section('Информация о клиенте')
        client_layout = QVBoxLayout()
        client_layout.setSpacing(15)
        
        # ФИО клиента
        self.customer_name = self.create_styled_input('Введите полное ФИО клиента')
        client_layout.addWidget(self.create_field_label('ФИО клиента *', 'Полное имя клиента'))
        client_layout.addWidget(self.customer_name)
        
        # Телефон
        self.customer_phone = self.create_styled_input('+7 (___) ___-__-__')
        self.customer_phone.textChanged.connect(self.validate_phone)
        client_layout.addWidget(self.create_field_label('Телефон *', 'Контактный номер телефона'))
        client_layout.addWidget(self.customer_phone)
        
        # Компания
        self.company_name = self.create_styled_input('Название компании (необязательно)')
        client_layout.addWidget(self.create_field_label('Компания', 'Название организации клиента'))
        client_layout.addWidget(self.company_name)
        
        client_section.setLayout(client_layout)
        layout.addWidget(client_section)
        
        # Секция 2: Параметры заказа
        order_section = self.create_section('Параметры заказа')
        order_layout = QVBoxLayout()
        order_layout.setSpacing(15)
        
        # Требуемый объем
        self.required_volume = self.create_styled_input('Введите объем в тоннах')
        self.required_volume.textChanged.connect(self.validate_volume)
        order_layout.addWidget(self.create_field_label('Требуемый объем (т) *', 'Объем заказа в тоннах'))
        order_layout.addWidget(self.required_volume)
        
        # Срок поставки
        self.deadline = self.QDateEdit()
        self.deadline.setDate(self.QDate.currentDate().addDays(30))
        self.deadline.setCalendarPopup(True)
        self.deadline.setDisplayFormat('dd.MM.yyyy')
        self.deadline.setMinimumDate(self.QDate.currentDate())
        self.deadline.setStyleSheet(self.get_date_style())
        order_layout.addWidget(self.create_field_label('Срок поставки *', 'Крайний срок выполнения заказа'))
        order_layout.addWidget(self.deadline)
        
        # Стандарты качества
        self.quality_standards = self.QTextEdit()
        self.quality_standards.setPlaceholderText('Пример: {"purity": "99.0%", "density": "2.54", "moisture": "0.5%"}')
        self.quality_standards.setMaximumHeight(100)
        self.quality_standards.setStyleSheet(self.get_textarea_style())
        order_layout.addWidget(self.create_field_label('Стандарты качества (JSON)', 'Требования к качеству продукции в формате JSON'))
        order_layout.addWidget(self.quality_standards)
        
        order_section.setLayout(order_layout)
        layout.addWidget(order_section)
        
        # Секция 3: Доставка
        delivery_section = self.create_section('Информация о доставке')
        delivery_layout = QVBoxLayout()
        delivery_layout.setSpacing(15)
        
        # Регион
        self.region = self.QComboBox()
        self.region.setStyleSheet(self.get_combobox_style())
        self.load_regions()
        delivery_layout.addWidget(self.create_field_label('Регион *', 'Регион доставки'))
        delivery_layout.addWidget(self.region)
        
        # Город доставки
        self.delivery_city = self.QComboBox()
        self.delivery_city.setStyleSheet(self.get_combobox_style())
        self.load_cities()
        delivery_layout.addWidget(self.create_field_label('Город доставки *', 'Город назначения'))
        delivery_layout.addWidget(self.delivery_city)
        
        # Дата доставки
        self.delivery_date = self.QDateEdit()
        self.delivery_date.setDate(self.QDate.currentDate().addDays(30))
        self.delivery_date.setCalendarPopup(True)
        self.delivery_date.setDisplayFormat('dd.MM.yyyy')
        self.delivery_date.setMinimumDate(self.QDate.currentDate())
        self.delivery_date.setStyleSheet(self.get_date_style())
        delivery_layout.addWidget(self.create_field_label('Дата доставки *', 'Планируемая дата доставки'))
        delivery_layout.addWidget(self.delivery_date)
        
        delivery_section.setLayout(delivery_layout)
        layout.addWidget(delivery_section)
        
        # Кнопки действий
        buttons_layout = QHBoxLayout()
        buttons_layout.setSpacing(15)
        
        # Кнопка очистки формы
        clear_btn = QPushButton('Очистить форму')
        clear_btn.setStyleSheet("""
            QPushButton {
                background-color: #6c757d;
                color: white;
                border: none;
                padding: 14px 28px;
                border-radius: 6px;
                font-size: 14px;
                font-weight: bold;
                min-width: 150px;
            }
            QPushButton:hover {
                background-color: #5a6268;
            }
            QPushButton:pressed {
                background-color: #545b62;
            }
        """)
        clear_btn.clicked.connect(self.clear_form)
        buttons_layout.addWidget(clear_btn)
        
        buttons_layout.addStretch()
        
        # Кнопка отправки
        submit_btn = QPushButton('Создать заказ и скачать отчет')
        submit_btn.setStyleSheet("""
            QPushButton {
                background-color: #28a745;
                color: white;
                border: none;
                padding: 14px 28px;
                border-radius: 6px;
                font-size: 14px;
                font-weight: bold;
                min-width: 250px;
            }
            QPushButton:hover {
                background-color: #218838;
            }
            QPushButton:pressed {
                background-color: #1e7e34;
            }
        """)
        submit_btn.clicked.connect(self.submit_order)
        buttons_layout.addWidget(submit_btn)
        
        layout.addLayout(buttons_layout)
        
        layout.addStretch()
        
        content_widget.setLayout(layout)
        scroll_area.setWidget(content_widget)
        
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.addWidget(scroll_area)
        
        self.setLayout(main_layout)
    
    def create_section(self, title):
        """Создать секцию формы"""
        section = QFrame()
        section.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 12px;
                padding: 25px;
                border: 1px solid #e0e0e0;
            }
        """)
        
        # Заголовок секции
        section_title = QLabel(title)
        section_title.setFont(QFont('Arial', 16, QFont.Weight.Bold))
        section_title.setStyleSheet('color: #1f4788; margin-bottom: 15px; background-color: transparent;')
        
        return section
    
    def create_field_label(self, text, tooltip=''):
        """Создать метку поля с подсказкой"""
        label = QLabel(text)
        label.setFont(QFont('Arial', 11, QFont.Weight.Bold))
        label.setStyleSheet('color: #333333; background-color: transparent; margin-top: 5px;')
        if tooltip:
            label.setToolTip(tooltip)
        return label
    
    def create_styled_input(self, placeholder):
        """Создать стилизованное поле ввода"""
        input_field = self.QLineEdit()
        input_field.setPlaceholderText(placeholder)
        input_field.setStyleSheet("""
            QLineEdit {
                padding: 12px 15px;
                border: 2px solid #e0e0e0;
                border-radius: 6px;
                font-size: 13px;
                background-color: #ffffff;
                color: #000000;
            }
            QLineEdit:focus {
                border: 2px solid #1f4788;
                background-color: #f8f9fa;
            }
            QLineEdit:hover {
                border: 2px solid #b0b0b0;
            }
        """)
        input_field.setMinimumHeight(45)
        return input_field
    
    def get_combobox_style(self):
        """Получить стиль для комбобокса"""
        return """
            QComboBox {
                padding: 12px 15px;
                border: 2px solid #e0e0e0;
                border-radius: 6px;
                font-size: 13px;
                background-color: #ffffff;
                color: #000000;
                min-height: 45px;
            }
            QComboBox:focus {
                border: 2px solid #1f4788;
            }
            QComboBox:hover {
                border: 2px solid #b0b0b0;
            }
            QComboBox::drop-down {
                border: none;
                width: 30px;
            }
            QComboBox::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 6px solid #666666;
                margin-right: 10px;
            }
            QComboBox QAbstractItemView {
                border: 2px solid #1f4788;
                background-color: #ffffff;
                color: #000000;
                selection-background-color: #1f4788;
                selection-color: #ffffff;
                padding: 5px;
            }
        """
    
    def get_date_style(self):
        """Получить стиль для поля даты"""
        return """
            QDateEdit {
                padding: 12px 15px;
                border: 2px solid #e0e0e0;
                border-radius: 6px;
                font-size: 13px;
                background-color: #ffffff;
                color: #000000;
                min-height: 45px;
            }
            QDateEdit:focus {
                border: 2px solid #1f4788;
            }
            QDateEdit:hover {
                border: 2px solid #b0b0b0;
            }
            QDateEdit::drop-down {
                border: none;
                width: 30px;
            }
            QDateEdit::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 6px solid #666666;
                margin-right: 10px;
            }
        """
    
    def get_textarea_style(self):
        """Получить стиль для текстовой области"""
        return """
            QTextEdit {
                padding: 12px 15px;
                border: 2px solid #e0e0e0;
                border-radius: 6px;
                font-size: 13px;
                background-color: #ffffff;
                color: #000000;
                font-family: 'Courier New', monospace;
            }
            QTextEdit:focus {
                border: 2px solid #1f4788;
                background-color: #f8f9fa;
            }
            QTextEdit:hover {
                border: 2px solid #b0b0b0;
            }
        """
    
    def validate_phone(self, text):
        """Валидация телефона в реальном времени"""
        # Удаляем все нецифровые символы для проверки
        digits = ''.join(filter(str.isdigit, text))
        
        if text and len(digits) > 0:
            if not text.startswith('+7') and not text.startswith('8'):
                self.customer_phone.setStyleSheet("""
                    QLineEdit {
                        padding: 12px 15px;
                        border: 2px solid #dc3545;
                        border-radius: 6px;
                        font-size: 13px;
                        background-color: #fff5f5;
                        color: #000000;
                    }
                """)
            else:
                self.customer_phone.setStyleSheet("""
                    QLineEdit {
                        padding: 12px 15px;
                        border: 2px solid #28a745;
                        border-radius: 6px;
                        font-size: 13px;
                        background-color: #f0fff4;
                        color: #000000;
                    }
                """)
        else:
            self.customer_phone.setStyleSheet("""
                QLineEdit {
                    padding: 12px 15px;
                    border: 2px solid #e0e0e0;
                    border-radius: 6px;
                    font-size: 13px;
                    background-color: #ffffff;
                    color: #000000;
                }
                QLineEdit:focus {
                    border: 2px solid #1f4788;
                    background-color: #f8f9fa;
                }
            """)
    
    def validate_volume(self, text):
        """Валидация объема в реальном времени"""
        if text:
            try:
                volume = float(text)
                if volume > 0:
                    self.required_volume.setStyleSheet("""
                        QLineEdit {
                            padding: 12px 15px;
                            border: 2px solid #28a745;
                            border-radius: 6px;
                            font-size: 13px;
                            background-color: #f0fff4;
                            color: #000000;
                        }
                    """)
                else:
                    self.required_volume.setStyleSheet("""
                        QLineEdit {
                            padding: 12px 15px;
                            border: 2px solid #dc3545;
                            border-radius: 6px;
                            font-size: 13px;
                            background-color: #fff5f5;
                            color: #000000;
                        }
                    """)
            except ValueError:
                self.required_volume.setStyleSheet("""
                    QLineEdit {
                        padding: 12px 15px;
                        border: 2px solid #dc3545;
                        border-radius: 6px;
                        font-size: 13px;
                        background-color: #fff5f5;
                        color: #000000;
                    }
                """)
        else:
            self.required_volume.setStyleSheet("""
                QLineEdit {
                    padding: 12px 15px;
                    border: 2px solid #e0e0e0;
                    border-radius: 6px;
                    font-size: 13px;
                    background-color: #ffffff;
                    color: #000000;
                }
                QLineEdit:focus {
                    border: 2px solid #1f4788;
                    background-color: #f8f9fa;
                }
            """)
    
    def clear_form(self):
        """Очистить все поля формы"""
        from PyQt6.QtWidgets import QMessageBox
        
        reply = QMessageBox.question(
            self,
            'Очистка формы',
            'Вы уверены, что хотите очистить все поля формы?',
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.customer_name.clear()
            self.customer_phone.clear()
            self.company_name.clear()
            self.required_volume.clear()
            self.quality_standards.clear()
            self.deadline.setDate(self.QDate.currentDate().addDays(30))
            self.delivery_date.setDate(self.QDate.currentDate().addDays(30))
            if self.region.count() > 0:
                self.region.setCurrentIndex(0)
            if self.delivery_city.count() > 0:
                self.delivery_city.setCurrentIndex(0)
    
    def load_regions(self):
        """Загрузить список регионов"""
        try:
            self.db.connect()
            cursor = self.db.connection.cursor(dictionary=True)
            cursor.execute("SELECT region_name FROM region ORDER BY region_name")
            regions = cursor.fetchall()
            cursor.close()
            self.db.disconnect()
            
            for region in regions:
                self.region.addItem(region['region_name'])
        except Exception as e:
            print(f"Ошибка загрузки регионов: {e}")
    
    def load_cities(self):
        """Загрузить список городов"""
        try:
            self.db.connect()
            cursor = self.db.connection.cursor(dictionary=True)
            cursor.execute("SELECT id, city_name FROM cities ORDER BY city_name")
            cities = cursor.fetchall()
            cursor.close()
            self.db.disconnect()
            
            for city in cities:
                self.delivery_city.addItem(city['city_name'], city['id'])
        except Exception as e:
            print(f"Ошибка загрузки городов: {e}")
    
    def submit_order(self):
        """Отправить заказ и сгенерировать отчет"""
        from PyQt6.QtWidgets import QMessageBox, QFileDialog
        from utils.report_generator import ReportGenerator
        import json
        
        # Валидация
        if not self.customer_name.text() or not self.customer_phone.text():
            QMessageBox.warning(self, 'Ошибка', 'Заполните обязательные поля: ФИО и телефон')
            return
        
        if not self.required_volume.text().isdigit():
            QMessageBox.warning(self, 'Ошибка', 'Объем должен быть числом')
            return
        
        try:
            # Создаем клиента
            self.db.connect()
            cursor = self.db.connection.cursor(dictionary=True)
            
            # Получаем максимальный ID клиента
            cursor.execute("SELECT MAX(id) as max_id FROM customers")
            result = cursor.fetchone()
            new_customer_id = (result['max_id'] or 0) + 1
            
            # Вставляем клиента
            customer_data = {
                'id': new_customer_id,
                'name': self.customer_name.text(),
                'phone': self.customer_phone.text(),
                'company_name': self.company_name.text() or 'Не указано'
            }
            self.db.insert_row('customers', customer_data)
            
            # Создаем заказ
            quality_json = self.quality_standards.toPlainText() or '{"purity": "99.0%"}'
            try:
                json.loads(quality_json)  # Проверка валидности JSON
            except:
                quality_json = '{"purity": "99.0%"}'
            
            order_data = {
                'customers_id': new_customer_id,
                'required_volume': self.required_volume.text(),
                'deadline': self.deadline.date().toString('yyyy-MM-dd'),
                'quality_standards': quality_json,
                'region_name': self.region.currentText(),
                'delivery_city_id': self.delivery_city.currentData(),
                'delivery_date': self.delivery_date.date().toString('yyyy-MM-dd'),
                'order_status': 'new'
            }
            self.db.insert_row('order_information', order_data)
            
            cursor.close()
            self.db.disconnect()
            
            # Генерируем отчет
            file_path, _ = QFileDialog.getSaveFileName(
                self,
                'Сохранить отчет',
                f'order_{new_customer_id}_report.pdf',
                'PDF Files (*.pdf)'
            )
            
            if file_path:
                report_gen = ReportGenerator()
                result = report_gen.generate_delivery_report(self.db, new_customer_id)
                
                # Если отчет сгенерирован, копируем его в выбранное место
                if result:
                    import shutil
                    shutil.copy(result, file_path)
                
                QMessageBox.information(
                    self,
                    'Успех',
                    f'Заказ #{new_customer_id} создан успешно!\nОтчет сохранен: {file_path}'
                )
                
                # Очищаем форму
                self.customer_name.clear()
                self.customer_phone.clear()
                self.company_name.clear()
                self.required_volume.clear()
                self.quality_standards.clear()
            
        except Exception as e:
            QMessageBox.critical(self, 'Ошибка', f'Ошибка создания заказа: {str(e)}')
            print(f"Ошибка создания заказа: {e}")


class DashboardWidget(QWidget):
    """Виджет дашборда с основной статистикой"""
    
    def __init__(self, db_connection, user_manager):
        super().__init__()
        self.db = db_connection
        self.user_manager = user_manager
        self.init_ui()
        self.load_statistics()
    
    def init_ui(self):
        """Инициализация интерфейса дашборда"""
        # Создаем область прокрутки
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setStyleSheet("QScrollArea { border: none; background-color: #f5f5f5; }")
        
        # Создаем контейнер для содержимого
        content_widget = QWidget()
        content_widget.setStyleSheet("background-color: #f5f5f5;")
        
        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Заголовок
        title = QLabel('Панель управления')
        title.setFont(QFont('Arial', 20, QFont.Weight.Bold))
        title.setStyleSheet('color: #1f4788; margin-bottom: 10px; background-color: transparent;')
        layout.addWidget(title)
        
        # Информация о пользователе
        user_info = self.user_manager.get_current_user_info()
        role_name = self.user_manager.get_role_display_name(user_info['role'])
        
        user_label = QLabel(
            f'Пользователь: <b>{user_info["full_name"]}</b> | '
            f'Роль: <b>{role_name}</b> | '
            f'Время входа: <b>{datetime.now().strftime("%d.%m.%Y %H:%M")}</b>'
        )
        user_label.setStyleSheet("""
            background-color: #e7f3ff;
            padding: 12px;
            border-radius: 5px;
            border: 1px solid #b3d9ff;
            color: #004085;
            font-size: 13px;
            font-weight: bold;
        """)
        layout.addWidget(user_label)
        
        # Проверяем роль пользователя
        user_role = self.user_manager.current_role
        
        # Графики показываем только для admin, operator, technologist
        if user_role in ['admin', 'operator', 'technologist']:
            # Контейнер для статистических карточек
            cards_layout = QGridLayout()
            cards_layout.setSpacing(15)
            
            # Карточки статистики (без эмодзи и без "Всего записей")
            self.total_tables_card = self.create_stat_card('Таблиц', '0', '#1f4788')
            self.active_orders_card = self.create_stat_card('Активных заказов', '0', '#ffc107')
            self.production_card = self.create_stat_card('Производств', '0', '#17a2b8')
            self.customers_card = self.create_stat_card('Клиентов', '0', '#28a745')
            
            cards_layout.addWidget(self.total_tables_card, 0, 0)
            cards_layout.addWidget(self.active_orders_card, 0, 1)
            cards_layout.addWidget(self.production_card, 0, 2)
            cards_layout.addWidget(self.customers_card, 0, 3)
            
            layout.addLayout(cards_layout)
            
            # Графики - первый ряд
            charts_layout_1 = QHBoxLayout()
            charts_layout_1.setSpacing(15)
            
            # График распределения заказов по регионам
            self.regions_chart_view = self.create_regions_chart('Заказы по регионам')
            charts_layout_1.addWidget(self.regions_chart_view)
            
            # График типов доставки
            self.delivery_chart_view = self.create_delivery_chart('Типы доставки')
            charts_layout_1.addWidget(self.delivery_chart_view)
            
            layout.addLayout(charts_layout_1)
            
            # Графики - второй ряд
            charts_layout_2 = QHBoxLayout()
            charts_layout_2.setSpacing(15)
            
            # График динамики заказов
            self.orders_trend_chart_view = self.create_line_chart('Динамика заказов')
            charts_layout_2.addWidget(self.orders_trend_chart_view)
            
            # График источников сырья
            self.sources_chart_view = self.create_sources_chart('Источники сырья')
            charts_layout_2.addWidget(self.sources_chart_view)
            
            layout.addLayout(charts_layout_2)
        else:
            # Для обычного пользователя показываем сообщение
            info_label = QLabel('Для просмотра статистики обратитесь к администратору')
            info_label.setStyleSheet("""
                background-color: #fff3cd;
                padding: 20px;
                border-radius: 5px;
                border: 1px solid #ffc107;
                color: #856404;
                font-size: 14px;
            """)
            info_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            layout.addWidget(info_label)
        
        layout.addStretch()
        
        # Устанавливаем layout в content_widget
        content_widget.setLayout(layout)
        
        # Устанавливаем content_widget в scroll_area
        scroll_area.setWidget(content_widget)
        
        # Главный layout для виджета
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.addWidget(scroll_area)
        
        self.setLayout(main_layout)
    
    def create_stat_card(self, title, value, color):
        """Создать карточку статистики без эмодзи"""
        card = QFrame()
        card.setStyleSheet(f"""
            QFrame {{
                background-color: white;
                border-radius: 10px;
                border-left: 5px solid {color};
                padding: 20px;
                border: 1px solid #e0e0e0;
            }}
            QFrame:hover {{
                background-color: #f8f9fa;
                border: 1px solid {color};
            }}
        """)
        
        card_layout = QVBoxLayout()
        card_layout.setSpacing(10)
        
        # Заголовок
        title_label = QLabel(title)
        title_label.setFont(QFont('Arial', 12))
        title_label.setStyleSheet('color: #666;')
        card_layout.addWidget(title_label)
        
        # Значение
        value_label = QLabel(value)
        value_label.setFont(QFont('Arial', 32, QFont.Weight.Bold))
        value_label.setStyleSheet(f'color: {color};')
        value_label.setObjectName('value')
        card_layout.addWidget(value_label)
        
        card.setLayout(card_layout)
        return card
    
    def create_regions_chart(self, title):
        """Создать график распределения заказов по регионам"""
        series = QBarSeries()
        
        set0 = QBarSet("Количество заказов")
        set0.setColor(QColor("#1f4788"))
        
        categories = []
        values = []
        
        try:
            self.db.connect()
            cursor = self.db.connection.cursor(dictionary=True)
            
            # Получаем данные о заказах по регионам
            query = """
                SELECT r.region_name, COUNT(oi.customers_id) as order_count
                FROM region r
                LEFT JOIN location l ON r.id = l.region_id
                LEFT JOIN order_information oi ON r.region_name = oi.region_name
                GROUP BY r.id, r.region_name
                ORDER BY order_count DESC
                LIMIT 5
            """
            cursor.execute(query)
            results = cursor.fetchall()
            
            for row in results:
                categories.append(row['region_name'])
                values.append(row['order_count'])
            
            set0.append(values if values else [0])
            cursor.close()
            self.db.disconnect()
        except Exception as e:
            print(f"Ошибка загрузки данных регионов: {e}")
            categories = ["Регион 1", "Регион 2", "Регион 3", "Регион 4", "Регион 5"]
            values = [15, 12, 10, 8, 5]
            set0.append(values)
        
        series.append(set0)
        
        chart = QChart()
        chart.addSeries(series)
        chart.setTitle(title)
        chart.setTitleBrush(QColor("#333333"))
        chart.setAnimationOptions(QChart.AnimationOption.SeriesAnimations)
        chart.setBackgroundBrush(QColor("#ffffff"))
        
        axis_x = QBarCategoryAxis()
        axis_x.append(categories if categories else ["Нет данных"])
        axis_x.setLabelsColor(QColor("#333333"))
        chart.addAxis(axis_x, Qt.AlignmentFlag.AlignBottom)
        series.attachAxis(axis_x)
        
        axis_y = QValueAxis()
        axis_y.setRange(0, max(values) + 5 if values else 20)
        axis_y.setLabelsColor(QColor("#333333"))
        axis_y.setTitleText("Заказов")
        axis_y.setTitleBrush(QColor("#333333"))
        chart.addAxis(axis_y, Qt.AlignmentFlag.AlignLeft)
        series.attachAxis(axis_y)
        
        chart.legend().setVisible(False)
        
        chart_view = QChartView(chart)
        chart_view.setRenderHint(QPainter.RenderHint.Antialiasing)
        chart_view.setMinimumHeight(280)
        chart_view.setMaximumHeight(350)
        chart_view.setStyleSheet("background-color: white; border-radius: 5px;")
        
        return chart_view
    
    def create_delivery_chart(self, title):
        """Создать круговую диаграмму типов доставки"""
        series = QPieSeries()
        
        try:
            self.db.connect()
            cursor = self.db.connection.cursor(dictionary=True)
            
            # Получаем данные о типах доставки
            query = """
                SELECT stage1_transport_type as delivery_type, COUNT(*) as count
                FROM delivery_routes_summary
                GROUP BY stage1_transport_type
                UNION ALL
                SELECT stage2_transport_type as delivery_type, COUNT(*) as count
                FROM delivery_routes_summary
                WHERE stage2_transport_type IS NOT NULL
                GROUP BY stage2_transport_type
            """
            cursor.execute(query)
            results = cursor.fetchall()
            
            colors = ["#1f4788", "#28a745", "#ffc107", "#17a2b8", "#dc3545"]
            for idx, row in enumerate(results):
                slice_item = series.append(row['delivery_type'], row['count'])
                slice_item.setBrush(QColor(colors[idx % len(colors)]))
                slice_item.setLabelVisible(True)
                slice_item.setLabelColor(QColor("#000000"))
            
            cursor.close()
            self.db.disconnect()
        except Exception as e:
            print(f"Ошибка загрузки данных доставки: {e}")
            # Данные по умолчанию
            slice1 = series.append("Автомобильная", 45)
            slice1.setBrush(QColor("#1f4788"))
            slice1.setLabelVisible(True)
            
            slice2 = series.append("Железнодорожная", 30)
            slice2.setBrush(QColor("#28a745"))
            slice2.setLabelVisible(True)
            
            slice3 = series.append("Морская", 25)
            slice3.setBrush(QColor("#ffc107"))
            slice3.setLabelVisible(True)
        
        chart = QChart()
        chart.addSeries(series)
        chart.setTitle(title)
        chart.setTitleBrush(QColor("#333333"))
        chart.setAnimationOptions(QChart.AnimationOption.SeriesAnimations)
        chart.setBackgroundBrush(QColor("#ffffff"))
        chart.legend().setAlignment(Qt.AlignmentFlag.AlignBottom)
        chart.legend().setLabelColor(QColor("#333333"))
        
        chart_view = QChartView(chart)
        chart_view.setRenderHint(QPainter.RenderHint.Antialiasing)
        chart_view.setMinimumHeight(280)
        chart_view.setMaximumHeight(350)
        chart_view.setStyleSheet("background-color: white; border-radius: 5px;")
        
        return chart_view
    
    def create_line_chart(self, title):
        """Создать линейный график динамики заказов"""
        series = QLineSeries()
        series.setName("Заказы")
        series.setColor(QColor("#1f4788"))
        
        try:
            self.db.connect()
            cursor = self.db.connection.cursor(dictionary=True)
            
            # Получаем данные о заказах за последние 12 месяцев
            query = """
                SELECT
                    DATE_FORMAT(deadline, '%Y-%m') as month,
                    COUNT(*) as count
                FROM order_information
                WHERE deadline >= DATE_SUB(CURDATE(), INTERVAL 12 MONTH)
                GROUP BY month
                ORDER BY month
            """
            cursor.execute(query)
            results = cursor.fetchall()
            
            categories = []
            for idx, row in enumerate(results):
                series.append(idx, row['count'])
                categories.append(row['month'])
            
            cursor.close()
            self.db.disconnect()
        except Exception as e:
            print(f"Ошибка загрузки динамики заказов: {e}")
            # Данные по умолчанию
            categories = ["Янв", "Фев", "Мар", "Апр", "Май", "Июн"]
            for i, val in enumerate([10, 15, 12, 18, 20, 16]):
                series.append(i, val)
        
        chart = QChart()
        chart.addSeries(series)
        chart.setTitle(title)
        chart.setTitleBrush(QColor("#333333"))
        chart.setAnimationOptions(QChart.AnimationOption.SeriesAnimations)
        chart.setBackgroundBrush(QColor("#ffffff"))
        
        axis_x = QBarCategoryAxis()
        axis_x.append(categories if categories else ["Нет данных"])
        axis_x.setLabelsColor(QColor("#333333"))
        chart.addAxis(axis_x, Qt.AlignmentFlag.AlignBottom)
        series.attachAxis(axis_x)
        
        axis_y = QValueAxis()
        axis_y.setLabelsColor(QColor("#333333"))
        axis_y.setTitleText("Количество")
        axis_y.setTitleBrush(QColor("#333333"))
        chart.addAxis(axis_y, Qt.AlignmentFlag.AlignLeft)
        series.attachAxis(axis_y)
        
        chart.legend().setVisible(False)
        
        chart_view = QChartView(chart)
        chart_view.setRenderHint(QPainter.RenderHint.Antialiasing)
        chart_view.setMinimumHeight(280)
        chart_view.setMaximumHeight(350)
        chart_view.setStyleSheet("background-color: white; border-radius: 5px;")
        
        return chart_view
    
    def create_sources_chart(self, title):
        """Создать график источников сырья"""
        series = QBarSeries()
        
        set0 = QBarSet("Объем (тонн)")
        set0.setColor(QColor("#28a745"))
        
        categories = []
        values = []
        
        try:
            self.db.connect()
            cursor = self.db.connection.cursor(dictionary=True)
            
            # Получаем данные об источниках сырья
            query = """
                SELECT source_name, reserves as total_volume
                FROM mining_sources
                ORDER BY reserves DESC
                LIMIT 5
            """
            cursor.execute(query)
            results = cursor.fetchall()
            
            for row in results:
                categories.append(row['source_name'])
                values.append(row['total_volume'])
            
            set0.append(values if values else [0])
            cursor.close()
            self.db.disconnect()
        except Exception as e:
            print(f"Ошибка загрузки данных источников: {e}")
            categories = ["Источник 1", "Источник 2", "Источник 3", "Источник 4", "Источник 5"]
            values = [5000, 4500, 4000, 3500, 3000]
            set0.append(values)
        
        series.append(set0)
        
        chart = QChart()
        chart.addSeries(series)
        chart.setTitle(title)
        chart.setTitleBrush(QColor("#333333"))
        chart.setAnimationOptions(QChart.AnimationOption.SeriesAnimations)
        chart.setBackgroundBrush(QColor("#ffffff"))
        
        axis_x = QBarCategoryAxis()
        axis_x.append(categories if categories else ["Нет данных"])
        axis_x.setLabelsColor(QColor("#333333"))
        chart.addAxis(axis_x, Qt.AlignmentFlag.AlignBottom)
        series.attachAxis(axis_x)
        
        axis_y = QValueAxis()
        axis_y.setRange(0, max(values) + 1000 if values else 6000)
        axis_y.setLabelsColor(QColor("#333333"))
        axis_y.setTitleText("Тонн")
        axis_y.setTitleBrush(QColor("#333333"))
        chart.addAxis(axis_y, Qt.AlignmentFlag.AlignLeft)
        series.attachAxis(axis_y)
        
        chart.legend().setVisible(False)
        
        chart_view = QChartView(chart)
        chart_view.setRenderHint(QPainter.RenderHint.Antialiasing)
        chart_view.setMinimumHeight(280)
        chart_view.setMaximumHeight(350)
        chart_view.setStyleSheet("background-color: white; border-radius: 5px;")
        
        return chart_view
    
    def load_statistics(self):
        """Загрузить статистику"""
        # Загружаем статистику только для ролей с доступом к графикам
        user_role = self.user_manager.current_role
        if user_role not in ['admin', 'operator', 'technologist']:
            return
            
        try:
            self.db.connect()
            
            # Получаем список таблиц
            tables = self.db.get_tables()
            # Исключаем служебные таблицы
            tables = [t for t in tables if t != 'app_users']
            
            # Обновляем карточки
            self.update_card_value(self.total_tables_card, str(len(tables)))
            
            # Получаем количество активных заказов
            active_orders = self.db.get_table_count('order_information', {'order_status': 'new'})
            self.update_card_value(self.active_orders_card, str(active_orders))
            
            # Получаем количество производств
            production_count = self.db.get_table_count('location')
            self.update_card_value(self.production_card, str(production_count))
            
            # Получаем количество клиентов
            customers_count = self.db.get_table_count('customers')
            self.update_card_value(self.customers_card, str(customers_count))
            
            self.db.disconnect()
        except Exception as e:
            print(f"Ошибка загрузки статистики: {e}")
    
    def update_card_value(self, card, value):
        """Обновить значение в карточке"""
        value_label = card.findChild(QLabel, 'value')
        if value_label:
            value_label.setText(value)


class MainWindow(QMainWindow):
    """Главное окно приложения"""
    
    def __init__(self, user_manager):
        super().__init__()
        self.user_manager = user_manager
        self.db = DatabaseConnection()
        self.init_ui()
    
    def init_ui(self):
        """Инициализация интерфейса"""
        self.setWindowTitle('Soda delivery - Система управления базой данных')
        self.setGeometry(100, 50, 1400, 900)
        
        # Устанавливаем глобальный стиль для ЧЕРНОГО текста
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f5f5f5;
            }
            QWidget {
                color: #000000;
                background-color: #f5f5f5;
            }
            QLabel {
                color: #000000;
            }
            QLineEdit {
                color: #000000;
                background-color: #ffffff;
            }
            QTextEdit {
                color: #000000;
                background-color: #ffffff;
            }
            QTableWidget {
                color: #000000;
                background-color: #ffffff;
            }
            QTableWidget::item {
                color: #000000;
            }
            QHeaderView::section {
                color: #ffffff;
                background-color: #1f4788;
            }
            QComboBox {
                color: #000000;
                background-color: #ffffff;
            }
            QComboBox QAbstractItemView {
                color: #000000;
                background-color: #ffffff;
            }
            QPushButton {
                color: #000000;
            }
            QTabWidget::pane {
                border: none;
                background-color: #f5f5f5;
            }
            QTabBar::tab {
                background-color: #e0e0e0;
                color: #000000;
                padding: 12px 24px;
                margin-right: 2px;
                border-top-left-radius: 5px;
                border-top-right-radius: 5px;
                font-size: 13px;
                font-weight: bold;
            }
            QTabBar::tab:selected {
                background-color: #1f4788;
                color: #ffffff;
            }
            QTabBar::tab:hover:!selected {
                background-color: #c0c0c0;
            }
        """)
        
        # Центральный виджет
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Верхняя панель
        top_bar = self.create_top_bar()
        main_layout.addWidget(top_bar)
        
        # Вкладки
        self.tabs = QTabWidget()
        
        # Добавляем вкладки в зависимости от роли
        user_role = self.user_manager.current_role
        
        if user_role == 'user':
            # Для обычного пользователя показываем форму заказа
            self.order_form = OrderFormWidget(self.db, self.user_manager)
            self.tabs.addTab(self.order_form, 'Создать заказ')
        else:
            # Для остальных ролей показываем дашборд
            self.dashboard = DashboardWidget(self.db, self.user_manager)
            self.tabs.addTab(self.dashboard, 'Главная')
        
        # Остальные вкладки доступны всем
        self.table_viewer = TableViewer(self.db, self.user_manager)
        self.tabs.addTab(self.table_viewer, 'Таблицы')
        
        self.reports_widget = ReportsWidget(self.db, self.user_manager)
        self.tabs.addTab(self.reports_widget, 'Отчеты')
        
        self.search_widget = AdvancedSearchWidget(self.db, self.user_manager)
        self.tabs.addTab(self.search_widget, 'Поиск')
        
        # Вкладка управления пользователями (только для администратора)
        if self.user_manager.has_permission('manage_users'):
            self.user_management = UserManagementWidget(self.user_manager)
            self.tabs.addTab(self.user_management, 'Пользователи')
        
        main_layout.addWidget(self.tabs)
        
        central_widget.setLayout(main_layout)
        
        # Статусная строка
        self.statusBar().showMessage('Готов к работе')
    
    def create_top_bar(self):
        """Создать верхнюю панель"""
        top_bar = QFrame()
        top_bar.setStyleSheet("""
            QFrame {
                background-color: #1f4788;
                padding: 10px;
            }
            QLabel {
                color: white;
                font-size: 14px;
            }
            QPushButton {
                background-color: #2d5aa8;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #3d6ab8;
            }
        """)
        
        layout = QHBoxLayout()
        layout.setContentsMargins(15, 5, 15, 5)
        
        # Логотип и название
        title = QLabel('Soda delivery')
        title.setFont(QFont('Arial', 16, QFont.Weight.Bold))
        layout.addWidget(title)
        
        layout.addStretch()
        
        # Информация о пользователе
        user_info = self.user_manager.get_current_user_info()
        user_label = QLabel(f'{user_info["full_name"]}')
        layout.addWidget(user_label)
        
        # Кнопка выхода
        logout_btn = QPushButton('Выход')
        logout_btn.clicked.connect(self.logout)
        layout.addWidget(logout_btn)
        
        top_bar.setLayout(layout)
        return top_bar
    
    def logout(self):
        """Выход из системы"""
        reply = QMessageBox.question(
            self,
            'Выход',
            'Вы уверены, что хотите выйти?',
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.user_manager.logout()
            self.close()
            
            # Показываем окно входа снова
            from ui.login_window import LoginWindow
            login_window = LoginWindow(self.user_manager)
            
            def on_login_success(user_info):
                main_window = MainWindow(self.user_manager)
                main_window.show()
                # Сохраняем ссылку
                import sys
                from PyQt6.QtWidgets import QApplication
                app = QApplication.instance()
                app.main_window = main_window
            
            login_window.login_successful.connect(on_login_success)
            login_window.exec()
    
    def closeEvent(self, event):
        """Обработка закрытия окна"""
        self.db.disconnect()
        event.accept()