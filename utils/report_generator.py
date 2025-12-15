"""
Генератор отчетов для экспорта данных в различные форматы
"""
import os
from datetime import datetime
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import csv


class ReportGenerator:
    """Класс для генерации отчетов в различных форматах"""
    
    def __init__(self):
        """Инициализация генератора отчетов"""
        self.reports_dir = 'reports'
        self._ensure_reports_dir()
        self._register_fonts()
    
    def _ensure_reports_dir(self):
        """Создать директорию для отчетов, если её нет"""
        if not os.path.exists(self.reports_dir):
            os.makedirs(self.reports_dir)
    
    def _register_fonts(self):
        """Регистрация шрифтов для PDF"""
        try:
            # Регистрируем шрифты из корня проекта
            dejavu_normal = 'DejaVuSansCondensed.ttf'
            dejavu_bold = 'DejaVuSansCondensed-Bold.ttf'
            dejavu_oblique = 'DejaVuSansCondensed-Oblique.ttf'
            
            if os.path.exists(dejavu_normal):
                pdfmetrics.registerFont(TTFont('DejaVuSans', dejavu_normal))
            if os.path.exists(dejavu_bold):
                pdfmetrics.registerFont(TTFont('DejaVuSansBold', dejavu_bold))
            if os.path.exists(dejavu_oblique):
                pdfmetrics.registerFont(TTFont('DejaVuSansOblique', dejavu_oblique))
        except Exception as e:
            print(f"Предупреждение: не удалось зарегистрировать шрифты: {e}")
    
    def export_to_excel(self, data, columns, filename):
        """
        Экспорт данных в Excel
        
        Args:
            data: список кортежей или словарей с данными
            columns: список названий колонок
            filename: имя файла
            
        Returns:
            str: путь к созданному файлу или None при ошибке
        """
        try:
            filepath = os.path.join(self.reports_dir, filename)
            
            # Преобразуем словари в кортежи, если нужно
            if data and isinstance(data[0], dict):
                data = [tuple(row[col] for col in columns) for row in data]
            
            # Создаем книгу и лист
            wb = Workbook()
            ws = wb.active
            ws.title = "Отчет"
            
            # Стили для заголовков
            header_font = Font(bold=True, color="FFFFFF", size=12)
            header_fill = PatternFill(start_color="1F4788", end_color="1F4788", fill_type="solid")
            header_alignment = Alignment(horizontal="center", vertical="center")
            
            # Границы
            thin_border = Border(
                left=Side(style='thin'),
                right=Side(style='thin'),
                top=Side(style='thin'),
                bottom=Side(style='thin')
            )
            
            # Записываем заголовки
            for col_idx, column in enumerate(columns, 1):
                cell = ws.cell(row=1, column=col_idx, value=column)
                cell.font = header_font
                cell.fill = header_fill
                cell.alignment = header_alignment
                cell.border = thin_border
            
            # Записываем данные
            for row_idx, row_data in enumerate(data, 2):
                for col_idx, value in enumerate(row_data, 1):
                    cell = ws.cell(row=row_idx, column=col_idx, value=value)
                    cell.border = thin_border
                    cell.alignment = Alignment(vertical="center")
            
            # Автоматическая ширина колонок
            for column in ws.columns:
                max_length = 0
                column_letter = column[0].column_letter
                for cell in column:
                    try:
                        if len(str(cell.value)) > max_length:
                            max_length = len(str(cell.value))
                    except:
                        pass
                adjusted_width = min(max_length + 2, 50)
                ws.column_dimensions[column_letter].width = adjusted_width
            
            # Сохраняем файл
            wb.save(filepath)
            return filepath
            
        except Exception as e:
            print(f"Ошибка при экспорте в Excel: {e}")
            return None
    
    def export_to_csv(self, data, columns, filename):
        """
        Экспорт данных в CSV
        
        Args:
            data: список кортежей или словарей с данными
            columns: список названий колонок
            filename: имя файла
            
        Returns:
            str: путь к созданному файлу или None при ошибке
        """
        try:
            filepath = os.path.join(self.reports_dir, filename)
            
            # Преобразуем словари в кортежи, если нужно
            if data and isinstance(data[0], dict):
                data = [tuple(row[col] for col in columns) for row in data]
            
            with open(filepath, 'w', newline='', encoding='utf-8-sig') as csvfile:
                writer = csv.writer(csvfile)
                
                # Записываем заголовки
                writer.writerow(columns)
                
                # Записываем данные
                writer.writerows(data)
            
            return filepath
            
        except Exception as e:
            print(f"Ошибка при экспорте в CSV: {e}")
            return None
    
    def export_to_pdf(self, data, columns, filename, title="Отчет"):
        """
        Экспорт данных в PDF
        
        Args:
            data: список кортежей или словарей с данными
            columns: список названий колонок
            filename: имя файла
            title: заголовок отчета
            
        Returns:
            str: путь к созданному файлу или None при ошибке
        """
        try:
            filepath = os.path.join(self.reports_dir, filename)
            
            # Преобразуем словари в кортежи, если нужно
            if data and isinstance(data[0], dict):
                data = [tuple(row[col] for col in columns) for row in data]
            
            # Создаем документ
            doc = SimpleDocTemplate(
                filepath,
                pagesize=landscape(A4),
                rightMargin=30,
                leftMargin=30,
                topMargin=30,
                bottomMargin=30
            )
            
            # Контейнер для элементов
            elements = []
            
            # Стили
            styles = getSampleStyleSheet()
            
            # Создаем стиль для заголовка с поддержкой кириллицы
            try:
                title_style = ParagraphStyle(
                    'CustomTitle',
                    parent=styles['Heading1'],
                    fontName='DejaVuSansBold',
                    fontSize=16,
                    textColor=colors.HexColor('#1F4788'),
                    spaceAfter=30,
                    alignment=1  # Центрирование
                )
            except:
                title_style = styles['Heading1']
            
            # Добавляем заголовок
            elements.append(Paragraph(title, title_style))
            elements.append(Spacer(1, 0.2*inch))
            
            # Подготавливаем данные для таблицы
            table_data = [columns]
            for row in data:
                table_data.append([str(cell) if cell is not None else '' for cell in row])
            
            # Создаем таблицу
            table = Table(table_data)
            
            # Стиль таблицы
            table_style = TableStyle([
                # Заголовок
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1F4788')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'DejaVuSansBold' if 'DejaVuSansBold' in pdfmetrics.getRegisteredFontNames() else 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 10),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                
                # Данные
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
                ('FONTNAME', (0, 1), (-1, -1), 'DejaVuSans' if 'DejaVuSans' in pdfmetrics.getRegisteredFontNames() else 'Helvetica'),
                ('FONTSIZE', (0, 1), (-1, -1), 8),
                ('ALIGN', (0, 1), (-1, -1), 'LEFT'),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                
                # Границы
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.lightgrey]),
            ])
            
            table.setStyle(table_style)
            elements.append(table)
            
            # Добавляем информацию о дате создания
            elements.append(Spacer(1, 0.3*inch))
            date_text = f"Дата создания: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}"
            try:
                date_style = ParagraphStyle(
                    'DateStyle',
                    parent=styles['Normal'],
                    fontName='DejaVuSans',
                    fontSize=8,
                    textColor=colors.grey
                )
                elements.append(Paragraph(date_text, date_style))
            except:
                pass
            
            # Генерируем PDF
            doc.build(elements)
            return filepath
            
        except Exception as e:
            print(f"Ошибка при экспорте в PDF: {e}")
            return None
    
    def generate_statistics_report(self, db_connection):
        """
        Генерация статистического отчета по всей БД
        
        Args:
            db_connection: объект подключения к БД
            
        Returns:
            list: список кортежей со статистикой или None при ошибке
        """
        try:
            tables = db_connection.get_tables()
            stats = []
            
            for table in tables:
                if table == 'app_users':
                    continue
                
                # Получаем количество записей
                query = f"SELECT COUNT(*) FROM `{table}`"
                result = db_connection.execute_query(query)
                row_count = result[0][0] if result else 0
                
                # Получаем структуру таблицы
                structure = db_connection.get_table_structure(table)
                col_count = len(structure)
                
                stats.append((table, row_count, col_count))
            
            return stats
            
        except Exception as e:
            print(f"Ошибка при генерации статистики: {e}")
            return None
    
    def generate_custom_report(self, db_connection, query, title="Пользовательский отчет"):
        """
        Генерация отчета на основе пользовательского SQL-запроса
        
        Args:
            db_connection: объект подключения к БД
            query: SQL-запрос
            title: заголовок отчета
            
        Returns:
            str: путь к созданному файлу или None при ошибке
        """
        try:
            # Выполняем запрос
            result = db_connection.execute_query(query)
            
            if not result:
                return None
            
            # Получаем названия колонок из курсора
            cursor = db_connection.cursor
            columns = [desc[0] for desc in cursor.description]
            
            # Генерируем имя файла
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"custom_report_{timestamp}.xlsx"
            
            # Экспортируем в Excel
            return self.export_to_excel(result, columns, filename)
            
        except Exception as e:
            print(f"Ошибка при генерации пользовательского отчета: {e}")
            return None
    
    def generate_delivery_report(self, db_connection, order_id):
        """
        Генерация отчета о доставке заказа
        
        Args:
            db_connection: объект подключения к БД
            order_id: ID заказа (customers_id)
            
        Returns:
            str: путь к созданному файлу или None при ошибке
        """
        try:
            # Подключаемся к БД
            db_connection.connect()
            
            # Получаем информацию о заказе и клиенте
            query = f"""
                SELECT
                    c.id,
                    c.name,
                    c.phone,
                    c.company_name,
                    oi.required_volume,
                    oi.deadline,
                    oi.region_name,
                    oi.delivery_date,
                    oi.order_status
                FROM customers c
                INNER JOIN order_information oi ON c.id = oi.customers_id
                WHERE c.id = {order_id}
            """
            order_data = db_connection.execute_query(query)
            
            if not order_data:
                print(f"Заказ с ID {order_id} не найден")
                return None
            
            # Извлекаем данные (это словарь, т.к. cursor(dictionary=True))
            order = order_data[0]
            customers_id = order['id']
            customer_name = order['name']
            customer_phone = order['phone']
            company_name = order['company_name']
            required_volume = order['required_volume']
            deadline = order['deadline']
            region_name = order['region_name']
            delivery_date = order['delivery_date']
            order_status = order['order_status']
            
            # Получаем информацию о маршруте доставки
            route_query = f"""
                SELECT * FROM delivery_routes_summary
                WHERE order_id = {order_id}
                ORDER BY created_at DESC
                LIMIT 1
            """
            route_data = db_connection.execute_query(route_query)
            
            # Генерируем PDF отчет
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"delivery_report_{order_id}_{timestamp}.pdf"
            filepath = os.path.join(self.reports_dir, filename)
            
            doc = SimpleDocTemplate(filepath, pagesize=A4)
            elements = []
            styles = getSampleStyleSheet()
            
            # Заголовок
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontName='DejaVuSansBold',
                fontSize=18,
                textColor=colors.HexColor('#1F4788'),
                spaceAfter=20,
                alignment=1
            )
            elements.append(Paragraph(f"Отчет о доставке заказа №{order_id}", title_style))
            
            elements.append(Spacer(1, 0.4*inch))
            
            # Стили с DejaVu
            section_style = ParagraphStyle(
                'Section',
                parent=styles['Heading2'],
                fontName='DejaVuSansBold',
                fontSize=14,
                textColor=colors.HexColor('#1F4788'),
                spaceAfter=12,
                spaceBefore=12
            )
            
            normal_style = ParagraphStyle(
                'CustomNormal',
                parent=styles['Normal'],
                fontName='DejaVuSans',
                fontSize=11,
                leading=14
            )
            
            bold_style = ParagraphStyle(
                'CustomBold',
                parent=styles['Normal'],
                fontName='DejaVuSansBold',
                fontSize=11,
                leading=14,
                textColor=colors.HexColor('#1F4788')
            )
            
            # РАЗДЕЛ 1: Информация о заказе
            elements.append(Paragraph("ИНФОРМАЦИЯ О ЗАКАЗЕ", section_style))
            
            order_info_data = [
                ['ID заказа:', str(customers_id)],
                ['Клиент:', str(customer_name) if customer_name else 'Не указан'],
                ['Телефон:', str(customer_phone) if customer_phone else 'Не указан'],
                ['Компания:', str(company_name) if company_name else 'Не указана'],
                ['Требуемый объем:', f"{required_volume} тонн" if required_volume else 'Не указан'],
                ['Крайний срок:', str(deadline)[:10] if deadline else 'Не указан'],
                ['Регион:', str(region_name) if region_name else 'Не указан'],
                ['Дата доставки:', str(delivery_date) if delivery_date else 'Не указана'],
                ['Статус:', str(order_status) if order_status else 'Не указан']
            ]
            
            order_table = Table(order_info_data, colWidths=[2*inch, 4.5*inch])
            order_table.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#F0F0F0')),
                ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
                ('ALIGN', (0, 0), (0, -1), 'RIGHT'),
                ('ALIGN', (1, 0), (1, -1), 'LEFT'),
                ('FONTNAME', (0, 0), (0, -1), 'DejaVuSansBold'),
                ('FONTNAME', (1, 0), (1, -1), 'DejaVuSans'),
                ('FONTSIZE', (0, 0), (-1, -1), 10),
                ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                ('LEFTPADDING', (0, 0), (-1, -1), 12),
                ('RIGHTPADDING', (0, 0), (-1, -1), 12),
                ('TOPPADDING', (0, 0), (-1, -1), 8),
                ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
            ]))
            elements.append(order_table)
            
            # РАЗДЕЛ 2: Маршрут доставки
            if route_data and len(route_data) > 0:
                route = route_data[0]
                
                # Безопасное извлечение данных маршрута из словаря
                def safe_get(data, key, default='N/A'):
                    try:
                        value = data.get(key, default)
                        return value if value is not None else default
                    except (AttributeError, TypeError):
                        return default
                
                elements.append(Spacer(1, 0.3*inch))
                elements.append(Paragraph("МАРШРУТ ДОСТАВКИ", section_style))
                
                # Полный маршрут крупным текстом
                full_route = safe_get(route, 'full_route', 'Маршрут не рассчитан')
                route_text = ParagraphStyle(
                    'RouteText',
                    parent=styles['Normal'],
                    fontName='DejaVuSans',
                    fontSize=10,
                    textColor=colors.HexColor('#2C5F2D'),
                    alignment=1,
                    spaceAfter=15
                )
                elements.append(Paragraph(full_route, route_text))
                
                # ЭТАП 1: Добыча сырья
                elements.append(Spacer(1, 0.2*inch))
                elements.append(Paragraph("ЭТАП 1: Добыча сырья", bold_style))
                elements.append(Spacer(1, 0.1*inch))
                
                stage1_data = [
                    ['Источник:', str(safe_get(route, 'mining_source_name'))],
                    ['Город добычи:', str(safe_get(route, 'mining_city_name'))],
                    ['Расстояние до производства:', f"{safe_get(route, 'distance_mining_to_production')} км"],
                    ['Транспорт:', str(safe_get(route, 'stage1_transport_type')).upper()],
                    ['Количество грузовиков:', str(safe_get(route, 'stage1_trucks_count', '0'))],
                    ['Количество вагонов:', str(safe_get(route, 'stage1_train_cars_count', '0'))],
                    ['Время в пути:', f"{safe_get(route, 'stage1_hours')} часов"]
                ]
                
                stage1_table = Table(stage1_data, colWidths=[2.5*inch, 4*inch])
                stage1_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#E8F5E9')),
                    ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
                    ('ALIGN', (0, 0), (0, -1), 'RIGHT'),
                    ('ALIGN', (1, 0), (1, -1), 'LEFT'),
                    ('FONTNAME', (0, 0), (-1, -1), 'DejaVuSans'),
                    ('FONTSIZE', (0, 0), (-1, -1), 9),
                    ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                    ('LEFTPADDING', (0, 0), (-1, -1), 10),
                    ('RIGHTPADDING', (0, 0), (-1, -1), 10),
                    ('TOPPADDING', (0, 0), (-1, -1), 6),
                    ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
                ]))
                elements.append(stage1_table)
                
                # ЭТАП 2: Производство
                elements.append(Spacer(1, 0.2*inch))
                elements.append(Paragraph("ЭТАП 2: Производство", bold_style))
                elements.append(Spacer(1, 0.1*inch))
                
                stage2_data = [
                    ['Завод:', str(safe_get(route, 'production_location_name'))],
                    ['Город:', str(safe_get(route, 'production_city_name'))],
                    ['Производственная мощность:', f"{safe_get(route, 'production_capacity')} т/день"],
                    ['Складская емкость:', f"{safe_get(route, 'storage_capacity')} тонн"],
                    ['Дней хранения:', str(safe_get(route, 'storage_days'))],
                    ['Макс. дней хранения:', str(safe_get(route, 'storage_days_max'))]
                ]
                
                stage2_table = Table(stage2_data, colWidths=[2.5*inch, 4*inch])
                stage2_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#FFF3E0')),
                    ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
                    ('ALIGN', (0, 0), (0, -1), 'RIGHT'),
                    ('ALIGN', (1, 0), (1, -1), 'LEFT'),
                    ('FONTNAME', (0, 0), (-1, -1), 'DejaVuSans'),
                    ('FONTSIZE', (0, 0), (-1, -1), 9),
                    ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                    ('LEFTPADDING', (0, 0), (-1, -1), 10),
                    ('RIGHTPADDING', (0, 0), (-1, -1), 10),
                    ('TOPPADDING', (0, 0), (-1, -1), 6),
                    ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
                ]))
                elements.append(stage2_table)
                
                # ЭТАП 3: Доставка клиенту
                elements.append(Spacer(1, 0.2*inch))
                elements.append(Paragraph("ЭТАП 3: Доставка клиенту", bold_style))
                elements.append(Spacer(1, 0.1*inch))
                
                stage3_data = [
                    ['Город доставки:', str(safe_get(route, 'delivery_city_name'))],
                    ['Расстояние от завода:', f"{safe_get(route, 'distance_production_to_delivery')} км"],
                    ['Транспорт:', str(safe_get(route, 'stage2_transport_type')).upper()],
                    ['Количество грузовиков:', str(safe_get(route, 'stage2_trucks_count', '0'))],
                    ['Количество вагонов:', str(safe_get(route, 'stage2_train_cars_count', '0'))],
                    ['Время в пути:', f"{safe_get(route, 'stage2_hours')} часов"]
                ]
                
                stage3_table = Table(stage3_data, colWidths=[2.5*inch, 4*inch])
                stage3_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#E3F2FD')),
                    ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
                    ('ALIGN', (0, 0), (0, -1), 'RIGHT'),
                    ('ALIGN', (1, 0), (1, -1), 'LEFT'),
                    ('FONTNAME', (0, 0), (-1, -1), 'DejaVuSans'),
                    ('FONTSIZE', (0, 0), (-1, -1), 9),
                    ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                    ('LEFTPADDING', (0, 0), (-1, -1), 10),
                    ('RIGHTPADDING', (0, 0), (-1, -1), 10),
                    ('TOPPADDING', (0, 0), (-1, -1), 6),
                    ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
                ]))
                elements.append(stage3_table)
                
                # ИТОГО
                elements.append(Spacer(1, 0.3*inch))
                elements.append(Paragraph("ИТОГОВЫЕ ПОКАЗАТЕЛИ", section_style))
                
                total_data = [
                    ['Общее расстояние:', f"{safe_get(route, 'total_distance_km')} км"],
                    ['Общее время в пути:', f"{safe_get(route, 'total_hours')} часов"],
                    ['Общее время доставки:', f"{safe_get(route, 'total_delivery_days')} дней"]
                ]
                
                total_table = Table(total_data, colWidths=[2.5*inch, 4*inch])
                total_table.setStyle(TableStyle([
                    ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#FFFDE7')),
                    ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
                    ('ALIGN', (0, 0), (0, -1), 'RIGHT'),
                    ('ALIGN', (1, 0), (1, -1), 'LEFT'),
                    ('FONTNAME', (0, 0), (-1, -1), 'DejaVuSansBold'),
                    ('FONTSIZE', (0, 0), (-1, -1), 11),
                    ('GRID', (0, 0), (-1, -1), 1, colors.HexColor('#FBC02D')),
                    ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                    ('LEFTPADDING', (0, 0), (-1, -1), 12),
                    ('RIGHTPADDING', (0, 0), (-1, -1), 12),
                    ('TOPPADDING', (0, 0), (-1, -1), 10),
                    ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
                ]))
                elements.append(total_table)
            else:
                elements.append(Spacer(1, 0.2*inch))
                warning_style = ParagraphStyle(
                    'Warning',
                    parent=styles['Normal'],
                    fontName='DejaVuSansBold',
                    fontSize=11,
                    textColor=colors.red
                )
                elements.append(Paragraph("ВНИМАНИЕ: Маршрут доставки еще не рассчитан", warning_style))
            
            # Дата создания
            elements.append(Spacer(1, 0.5*inch))
            date_text = f"Дата создания отчета: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}"
            try:
                date_style = ParagraphStyle(
                    'DateStyle',
                    parent=styles['Normal'],
                    fontName='DejaVuSans',
                    fontSize=8,
                    textColor=colors.grey
                )
                elements.append(Paragraph(date_text, date_style))
            except:
                pass
            
            doc.build(elements)
            
            # Отключаемся от БД
            db_connection.disconnect()
            
            return filepath
            
        except Exception as e:
            import traceback
            print(f"Ошибка при генерации отчета о доставке: {e}")
            print(f"Тип ошибки: {type(e).__name__}")
            print(f"Traceback:")
            traceback.print_exc()
            
            # Отключаемся от БД в случае ошибки
            try:
                db_connection.disconnect()
            except:
                pass
            
            return None