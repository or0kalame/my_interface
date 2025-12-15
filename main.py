"""
Главный файл запуска приложения Database Manager
"""
import sys
from PyQt6.QtWidgets import QApplication, QMessageBox
from PyQt6.QtCore import Qt
from database.user_manager import UserManager
from ui.login_window import LoginWindow
from ui.main_window import MainWindow


def main():
    """Главная функция приложения"""
    # Создаем приложение
    app = QApplication(sys.argv)
    app.setApplicationName('Database Manager')
    app.setOrganizationName('Database Manager')
    
    # Устанавливаем стиль приложения
    app.setStyle('Fusion')
    
    # Инициализируем менеджер пользователей
    user_manager = UserManager()
    
    try:
        # Инициализируем таблицу пользователей
        user_manager.initialize_users_table()
    except Exception as e:
        QMessageBox.critical(
            None,
            'Ошибка инициализации',
            f'Не удалось инициализировать систему:\n{e}\n\n'
            'Проверьте подключение к базе данных и настройки в файле .env'
        )
        return 1
    
    # Показываем окно входа
    login_window = LoginWindow(user_manager)
    
    # Обработчик успешного входа
    def on_login_success(user_info):
        """Обработка успешного входа"""
        # Создаем и показываем главное окно
        main_window = MainWindow(user_manager)
        main_window.show()
        
        # Сохраняем ссылку на главное окно
        app.main_window = main_window
    
    login_window.login_successful.connect(on_login_success)
    
    # Показываем окно входа
    if login_window.exec() != LoginWindow.DialogCode.Accepted:
        return 0
    
    # Запускаем главный цикл приложения
    return app.exec()


if __name__ == '__main__':
    sys.exit(main())