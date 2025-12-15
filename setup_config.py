"""
Скрипт для создания файла конфигурации .env
"""

def create_env_file():
    """Создать файл .env с настройками подключения к БД"""
    
    env_content = """# Database Configuration
DB_HOST=178.154.204.143
DB_PORT=3306
DB_USER=mysql
DB_PASSWORD=mysql
DB_NAME=mydb

# Application Settings
APP_SECRET_KEY=your_secret_key_here
"""
    
    try:
        with open('.env', 'w', encoding='utf-8') as f:
            f.write(env_content)
        print("✅ Файл .env успешно создан!")
        print("\n📝 Содержимое файла .env:")
        print(env_content)
        print("\n⚠️  ВАЖНО: Если пароль отличается от 'mysql', отредактируйте файл .env")
    except Exception as e:
        print(f"❌ Ошибка создания файла .env: {e}")


if __name__ == '__main__':
    print("🔧 Настройка конфигурации Database Manager\n")
    create_env_file()