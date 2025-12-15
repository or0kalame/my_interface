"""
Модуль для управления пользователями и аутентификацией
"""
import bcrypt
from database.db_connection import DatabaseConnection


class UserManager:
    """Класс для управления пользователями"""
    
    # Роли пользователей
    ROLE_ADMIN = 'admin'
    ROLE_USER = 'user'
    ROLE_OPERATOR = 'operator'
    ROLE_TECHNOLOGIST = 'technologist'
    
    # Права доступа для каждой роли
    PERMISSIONS = {
        ROLE_ADMIN: {
            'view': True,
            'insert': True,
            'update': True,
            'delete': True,
            'create_table': True,
            'drop_table': True,
            'add_column': True,
            'manage_users': True,
            'generate_reports': True,
            'advanced_search': True
        },
        ROLE_USER: {
            'view': True,
            'insert': False,
            'update': False,
            'delete': False,
            'create_table': False,
            'drop_table': False,
            'add_column': False,
            'manage_users': False,
            'generate_reports': True,
            'advanced_search': True
        },
        ROLE_OPERATOR: {
            'view': True,
            'insert': True,
            'update': True,
            'delete': False,
            'create_table': False,
            'drop_table': False,
            'add_column': False,
            'manage_users': False,
            'generate_reports': True,
            'advanced_search': True,
            'allowed_tables': ['production_batch', 'order_information']  # Ввод показателей
        },
        ROLE_TECHNOLOGIST: {
            'view': True,
            'insert': True,
            'update': True,
            'delete': False,
            'create_table': False,
            'drop_table': False,
            'add_column': False,
            'manage_users': False,
            'generate_reports': True,
            'advanced_search': True,
            'allowed_tables': ['method', 'enviromental_standards', 'enviromental_standards_allowed_methods']  # ГОСТы и нормы
        }
    }
    
    def __init__(self):
        self.db = DatabaseConnection()
        self.current_user = None
        self.current_role = None
    
    def initialize_users_table(self):
        """Создать таблицу пользователей, если она не существует"""
        self.db.connect()
        
        # Проверяем, существует ли таблица
        tables = self.db.get_tables()
        if 'app_users' not in tables:
            # Создаем таблицу пользователей
            columns = {
                'id': 'INT AUTO_INCREMENT PRIMARY KEY',
                'username': 'VARCHAR(50) UNIQUE NOT NULL',
                'password_hash': 'VARCHAR(255) NOT NULL',
                'role': 'VARCHAR(20) NOT NULL',
                'full_name': 'VARCHAR(100)',
                'email': 'VARCHAR(100)',
                'created_at': 'TIMESTAMP DEFAULT CURRENT_TIMESTAMP',
                'last_login': 'TIMESTAMP NULL'
            }
            self.db.create_table('app_users', columns)
            
            # Создаем пользователей по умолчанию
            self._create_default_users()
        
        self.db.disconnect()
    
    def _create_default_users(self):
        """Создать пользователей по умолчанию"""
        default_users = [
            {
                'username': 'admin',
                'password': 'admin123',
                'role': self.ROLE_ADMIN,
                'full_name': 'Администратор',
                'email': 'admin@example.com'
            },
            {
                'username': 'user',
                'password': 'user123',
                'role': self.ROLE_USER,
                'full_name': 'Пользователь',
                'email': 'user@example.com'
            },
            {
                'username': 'operator',
                'password': 'operator123',
                'role': self.ROLE_OPERATOR,
                'full_name': 'Оператор',
                'email': 'operator@example.com'
            },
            {
                'username': 'technologist',
                'password': 'tech123',
                'role': self.ROLE_TECHNOLOGIST,
                'full_name': 'Технолог',
                'email': 'technologist@example.com'
            }
        ]
        
        for user_data in default_users:
            password = user_data.pop('password')
            password_hash = self._hash_password(password)
            user_data['password_hash'] = password_hash
            self.db.insert_row('app_users', user_data)
    
    def _hash_password(self, password):
        """Хешировать пароль"""
        return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    
    def _verify_password(self, password, password_hash):
        """Проверить пароль"""
        return bcrypt.checkpw(password.encode('utf-8'), password_hash.encode('utf-8'))
    
    def authenticate(self, username, password):
        """Аутентифицировать пользователя"""
        self.db.connect()
        
        query = "SELECT * FROM app_users WHERE username = %s"
        result = self.db.execute_query(query, (username,))
        
        if result and len(result) > 0:
            user = result[0]
            if self._verify_password(password, user['password_hash']):
                # Обновляем время последнего входа
                self.db.execute_update(
                    "UPDATE app_users SET last_login = NOW() WHERE id = %s",
                    (user['id'],)
                )
                
                self.current_user = user
                self.current_role = user['role']
                self.db.disconnect()
                return True
        
        self.db.disconnect()
        return False
    
    def logout(self):
        """Выйти из системы"""
        self.current_user = None
        self.current_role = None
    
    def has_permission(self, permission):
        """Проверить, есть ли у текущего пользователя указанное разрешение"""
        if not self.current_role:
            return False
        
        permissions = self.PERMISSIONS.get(self.current_role, {})
        return permissions.get(permission, False)
    
    def can_access_table(self, table_name, operation='view'):
        """Проверить, может ли пользователь работать с указанной таблицей"""
        if not self.current_role:
            return False
        
        # Администратор имеет доступ ко всем таблицам
        if self.current_role == self.ROLE_ADMIN:
            return True
        
        # Проверяем базовое разрешение на операцию
        if not self.has_permission(operation):
            return False
        
        # Для ролей с ограниченным доступом к таблицам
        permissions = self.PERMISSIONS.get(self.current_role, {})
        allowed_tables = permissions.get('allowed_tables')
        
        if allowed_tables:
            return table_name in allowed_tables
        
        # Если нет ограничений по таблицам, разрешаем доступ
        return True
    
    def get_all_users(self):
        """Получить список всех пользователей"""
        if not self.has_permission('manage_users'):
            return []
        
        self.db.connect()
        query = "SELECT id, username, role, full_name, email, created_at, last_login FROM app_users"
        result = self.db.execute_query(query)
        self.db.disconnect()
        return result if result else []
    
    def create_user(self, username, password, role, full_name=None, email=None):
        """Создать нового пользователя"""
        if not self.has_permission('manage_users'):
            return False
        
        self.db.connect()
        
        password_hash = self._hash_password(password)
        user_data = {
            'username': username,
            'password_hash': password_hash,
            'role': role,
            'full_name': full_name,
            'email': email
        }
        
        result = self.db.insert_row('app_users', user_data)
        self.db.disconnect()
        return result
    
    def update_user(self, user_id, **kwargs):
        """Обновить данные пользователя"""
        if not self.has_permission('manage_users'):
            return False
        
        self.db.connect()
        
        # Если обновляется пароль, хешируем его
        if 'password' in kwargs:
            kwargs['password_hash'] = self._hash_password(kwargs.pop('password'))
        
        result = self.db.update_row('app_users', kwargs, f"id = {user_id}")
        self.db.disconnect()
        return result
    
    def delete_user(self, user_id):
        """Удалить пользователя"""
        if not self.has_permission('manage_users'):
            return False
        
        # Нельзя удалить самого себя
        if self.current_user and self.current_user['id'] == user_id:
            return False
        
        self.db.connect()
        result = self.db.delete_row('app_users', f"id = {user_id}")
        self.db.disconnect()
        return result
    
    def get_current_user_info(self):
        """Получить информацию о текущем пользователе"""
        return self.current_user
    
    def get_role_display_name(self, role):
        """Получить отображаемое имя роли"""
        role_names = {
            self.ROLE_ADMIN: 'Администратор',
            self.ROLE_USER: 'Пользователь',
            self.ROLE_OPERATOR: 'Оператор',
            self.ROLE_TECHNOLOGIST: 'Технолог'
        }
        return role_names.get(role, role)
    
    def get_available_roles(self):
        """Получить список доступных ролей"""
        return [
            (self.ROLE_ADMIN, 'Администратор'),
            (self.ROLE_USER, 'Пользователь'),
            (self.ROLE_OPERATOR, 'Оператор'),
            (self.ROLE_TECHNOLOGIST, 'Технолог')
        ]