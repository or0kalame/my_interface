"""
Словарь переводов названий столбцов таблиц на русский язык
"""

COLUMN_TRANSLATIONS = {
    # Таблица cities
    'cities': {
        'id': 'ID',
        'city_name': 'Название города',
        'region_id': 'ID региона'
    },
    
    # Таблица customers
    'customers': {
        'id': 'ID',
        'name': 'ФИО',
        'phone': 'Телефон',
        'company_name': 'Название компании'
    },
    
    # Таблица delivery_routes_summary
    'delivery_routes_summary': {
        'id': 'ID',
        'order_id': 'ID заказа',
        'mining_source_id': 'ID источника добычи',
        'mining_source_name': 'Название источника',
        'mining_city_name': 'Город добычи',
        'production_location_id': 'ID производства',
        'production_location_name': 'Название производства',
        'production_city_name': 'Город производства',
        'production_capacity': 'Мощность производства',
        'storage_capacity': 'Складская емкость',
        'storage_days': 'Дни хранения',
        'storage_days_max': 'Макс. дни хранения',
        'distance_mining_to_production': 'Расстояние добыча-производство',
        'distance_production_to_delivery': 'Расстояние производство-доставка',
        'total_distance_km': 'Общее расстояние (км)',
        'stage1_transport_type': 'Тип транспорта (этап 1)',
        'stage1_trucks_count': 'Кол-во грузовиков (этап 1)',
        'stage1_train_cars_count': 'Кол-во вагонов (этап 1)',
        'stage1_hours': 'Часов (этап 1)',
        'stage2_transport_type': 'Тип транспорта (этап 2)',
        'stage2_trucks_count': 'Кол-во грузовиков (этап 2)',
        'stage2_train_cars_count': 'Кол-во вагонов (этап 2)',
        'stage2_hours': 'Часов (этап 2)',
        'delivery_city_name': 'Город доставки',
        'total_hours': 'Всего часов',
        'total_delivery_days': 'Всего дней доставки',
        'full_route': 'Полный маршрут',
        'created_at': 'Дата создания'
    },
    
    # Таблица enviromental_standards
    'enviromental_standards': {
        'id': 'ID',
        'description': 'Описание',
        'LinkToFile': 'Ссылка на файл',
        'region_id': 'ID региона'
    },
    
    # Таблица enviromental_standards_allowed_methods
    'enviromental_standards_allowed_methods': {
        'enviromental_standards_id': 'ID экостандарта',
        'method_id': 'ID метода'
    },
    
    # Таблица location
    'location': {
        'id': 'ID',
        'location_name': 'Название',
        'address': 'Адрес',
        'area_size': 'Площадь',
        'region_id': 'ID региона',
        'statuses_id': 'ID статуса',
        'production_capacity': 'Производственная мощность',
        'storage_capacity': 'Складская емкость',
        'storage_days_max': 'Макс. дни хранения'
    },
    
    # Таблица method
    'method': {
        'id': 'ID',
        'name': 'Название',
        'efficiency': 'Эффективность',
        'raw_materials': 'Сырье',
        'eco_damage': 'Экологический ущерб'
    },
    
    # Таблица mining_sources
    'mining_sources': {
        'id': 'ID',
        'source_name': 'Название источника',
        'source_type': 'Тип источника',
        'city_id': 'ID города',
        'region_id': 'ID региона',
        'daily_capacity': 'Суточная мощность',
        'reserves': 'Запасы'
    },
    
    # Таблица mining_to_production
    'mining_to_production': {
        'id': 'ID',
        'mining_source_id': 'ID источника добычи',
        'production_location_id': 'ID производства',
        'distance_km': 'Расстояние (км)',
        'transport_type': 'Тип транспорта'
    },
    
    # Таблица order_information
    'order_information': {
        'customers_id': 'ID клиента',
        'required_volume': 'Требуемый объем',
        'deadline': 'Срок',
        'quality_standards': 'Стандарты качества',
        'region_name': 'Название региона',
        'delivery_city_id': 'ID города доставки',
        'delivery_date': 'Дата доставки',
        'order_status': 'Статус заказа'
    },
    
    # Таблица production_batch
    'production_batch': {
        'id': 'ID',
        'order_id': 'ID заказа',
        'mining_source_id': 'ID источника добычи',
        'production_location_id': 'ID производства',
        'method_id': 'ID метода',
        'volume_input': 'Входной объем',
        'volume_output': 'Выходной объем',
        'production_date': 'Дата производства',
        'storage_days': 'Дни хранения',
        'batch_status': 'Статус партии',
        'quality_result': 'Результат качества'
    },
    
    # Таблица region
    'region': {
        'id': 'ID',
        'region_name': 'Название региона'
    },
    
    # Таблица routes
    'routes': {
        'id': 'ID',
        'from_city_id': 'ID города отправления',
        'to_city_id': 'ID города назначения',
        'distance_km': 'Расстояние (км)',
        'transport_type': 'Тип транспорта'
    },
    
    # Таблица statuses
    'statuses': {
        'id': 'ID',
        'status': 'Статус'
    },
    
    # Таблица transportation_plan
    'transportation_plan': {
        'id': 'ID',
        'batch_id': 'ID партии',
        'stage': 'Этап',
        'from_point_id': 'ID точки отправления',
        'to_point_id': 'ID точки назначения',
        'distance_km': 'Расстояние (км)',
        'transport_type': 'Тип транспорта',
        'volume': 'Объем',
        'trucks_count': 'Кол-во грузовиков',
        'train_cars_count': 'Кол-во вагонов',
        'estimated_hours': 'Расчетное время (ч)'
    },
    
    # Таблица trigger_allowed_methods
    'trigger_allowed_methods': {
        'id': 'ID',
        'customers_id': 'ID клиента',
        'region_id': 'ID региона',
        'method_name': 'Название метода',
        'efficiency': 'Эффективность'
    },
    
    # Таблица trigger_region_check_results
    'trigger_region_check_results': {
        'id': 'ID',
        'customers_id': 'ID клиента',
        'requested_region': 'Запрошенный регион',
        'status': 'Статус',
        'message': 'Сообщение'
    }
}


def get_column_translation(table_name, column_name):
    """
    Получить русское название столбца
    
    Args:
        table_name: Название таблицы
        column_name: Название столбца
        
    Returns:
        Русское название столбца или оригинальное название, если перевод не найден
    """
    if table_name in COLUMN_TRANSLATIONS:
        return COLUMN_TRANSLATIONS[table_name].get(column_name, column_name)
    return column_name


def get_table_columns_translation(table_name):
    """
    Получить словарь переводов для всех столбцов таблицы
    
    Args:
        table_name: Название таблицы
        
    Returns:
        Словарь {column_name: russian_name} или пустой словарь
    """
    return COLUMN_TRANSLATIONS.get(table_name, {})