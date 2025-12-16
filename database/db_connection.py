"""
Модуль для работы с подключением к базе данных MySQL
"""
import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv

load_dotenv()


class DatabaseConnection:
    """Класс для управления подключением к базе данных"""
    
    def __init__(self):
        self.host = os.getenv('DB_HOST', '178.154.204.143')
        self.port = int(os.getenv('DB_PORT', 3306))
        self.user = os.getenv('DB_USER', 'mysql')
        self.password = os.getenv('DB_PASSWORD', '')
        self.database = os.getenv('DB_NAME', 'mydb')
        self.connection = None
        self.cursor = None
    
    def connect(self):
        """Установить соединение с базой данных"""
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                port=self.port,
                user=self.user,
                password=self.password,
                database=self.database,
                charset='utf8mb4',
                collation='utf8mb4_unicode_ci'
            )
            if self.connection.is_connected():
                self.cursor = self.connection.cursor(dictionary=True)
                return True
        except Error as e:
            print(f"Ошибка подключения к MySQL: {e}")
            return False
    
    def disconnect(self):
        """Закрыть соединение с базой данных"""
        if self.cursor:
            self.cursor.close()
        if self.connection and self.connection.is_connected():
            self.connection.close()
    
    def execute_query(self, query, params=None):
        """Выполнить SELECT запрос"""
        try:
            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)
            return self.cursor.fetchall()
        except Error as e:
            print(f"Ошибка выполнения запроса: {e}")
            return None
    
    def execute_update(self, query, params=None):
        """Выполнить INSERT/UPDATE/DELETE запрос"""
        try:
            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)
            self.connection.commit()
            return True
        except Error as e:
            print(f"Ошибка выполнения обновления: {e}")
            self.connection.rollback()
            return False
    
    def get_tables(self):
        """Получить список всех таблиц в базе данных"""
        query = "SHOW TABLES"
        result = self.execute_query(query)
        if result:
            return [list(row.values())[0] for row in result]
        return []
    
    def get_table_structure(self, table_name):
        """Получить структуру таблицы"""
        query = f"DESCRIBE {table_name}"
        return self.execute_query(query)
    
    def get_table_data(self, table_name, limit=None, offset=0, order_by=None, filters=None):
        """Получить данные из таблицы с возможностью фильтрации и сортировки"""
        query = f"SELECT * FROM `{table_name}`"
        
        # Добавляем фильтры
        if filters:
            where_clauses = []
            for column, value in filters.items():
                where_clauses.append(f"`{column}` LIKE %s")
            query += " WHERE " + " AND ".join(where_clauses)
        
        # Добавляем сортировку
        if order_by:
            # Экранируем имя колонки обратными кавычками для безопасности
            # order_by уже содержит направление (ASC/DESC)
            parts = order_by.strip().split()
            if len(parts) >= 2:
                col_name = parts[0]
                direction = parts[1].upper()
                # Убираем обратные кавычки если они уже есть
                col_name = col_name.strip('`')
                # Проверяем, что direction - это ASC или DESC
                if direction in ('ASC', 'DESC'):
                    query += f" ORDER BY `{col_name}` {direction}"
            else:
                # Только имя колонки без направления
                col_name = order_by.strip().strip('`')
                query += f" ORDER BY `{col_name}`"
        
        # Добавляем лимит и смещение
        if limit:
            query += f" LIMIT {limit} OFFSET {offset}"
        
        # Подготавливаем параметры для фильтров
        params = None
        if filters:
            params = tuple(f"%{value}%" for value in filters.values())
        
        return self.execute_query(query, params)
    
    def get_table_count(self, table_name, filters=None):
        """Получить количество записей в таблице"""
        query = f"SELECT COUNT(*) as count FROM `{table_name}`"
        
        if filters:
            where_clauses = []
            for column, value in filters.items():
                where_clauses.append(f"`{column}` LIKE %s")
            query += " WHERE " + " AND ".join(where_clauses)
        
        params = None
        if filters:
            params = tuple(f"%{value}%" for value in filters.values())
        
        result = self.execute_query(query, params)
        if result:
            return result[0]['count']
        return 0
    
    def insert_row(self, table_name, data):
        """Вставить новую строку в таблицу"""
        columns = ', '.join([f"`{col}`" for col in data.keys()])
        placeholders = ', '.join(['%s'] * len(data))
        query = f"INSERT INTO `{table_name}` ({columns}) VALUES ({placeholders})"
        return self.execute_update(query, tuple(data.values()))
    
    def update_row(self, table_name, data, condition):
        """Обновить строку в таблице"""
        set_clause = ', '.join([f"`{key}` = %s" for key in data.keys()])
        query = f"UPDATE `{table_name}` SET {set_clause} WHERE {condition}"
        return self.execute_update(query, tuple(data.values()))
    
    def delete_row(self, table_name, condition):
        """Удалить строку из таблицы"""
        query = f"DELETE FROM `{table_name}` WHERE {condition}"
        return self.execute_update(query)
    
    def add_column(self, table_name, column_name, column_type):
        """Добавить новый столбец в таблицу"""
        query = f"ALTER TABLE `{table_name}` ADD COLUMN `{column_name}` {column_type}"
        return self.execute_update(query)
    
    def create_table(self, table_name, columns):
        """Создать новую таблицу"""
        columns_def = ', '.join([f"`{name}` {dtype}" for name, dtype in columns.items()])
        query = f"CREATE TABLE `{table_name}` ({columns_def})"
        return self.execute_update(query)
    
    def drop_table(self, table_name):
        """Удалить таблицу"""
        query = f"DROP TABLE `{table_name}`"
        return self.execute_update(query)
    
    def search_in_table(self, table_name, search_term, columns=None):
        """Поиск по таблице"""
        if not columns:
            # Получаем все столбцы таблицы
            structure = self.get_table_structure(table_name)
            columns = [col['Field'] for col in structure]
        
        # Создаем условия поиска для каждого столбца
        search_conditions = []
        for column in columns:
            search_conditions.append(f"`{column}` LIKE %s")
        
        query = f"SELECT * FROM `{table_name}` WHERE {' OR '.join(search_conditions)}"
        params = tuple([f"%{search_term}%"] * len(columns))
        
        return self.execute_query(query, params)
    
    def call_procedure(self, procedure_name, params=None):
        """Вызвать хранимую процедуру"""
        try:
            if params:
                self.cursor.callproc(procedure_name, params)
            else:
                self.cursor.callproc(procedure_name)
            
            # Получаем результаты
            results = []
            for result in self.cursor.stored_results():
                results.extend(result.fetchall())
            
            return results
        except Error as e:
            print(f"Ошибка вызова процедуры: {e}")
            return None