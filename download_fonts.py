"""
Скрипт для загрузки шрифтов DejaVu
"""
import os
import urllib.request
import zipfile

def download_fonts():
    """Загрузить шрифты DejaVu"""
    fonts_dir = 'fonts'
    os.makedirs(fonts_dir, exist_ok=True)
    
    # URL для загрузки шрифтов DejaVu
    url = 'https://github.com/dejavu-fonts/dejavu-fonts/releases/download/version_2_37/dejavu-fonts-ttf-2.37.zip'
    zip_path = os.path.join(fonts_dir, 'dejavu-fonts.zip')
    
    print('Загрузка шрифтов DejaVu...')
    try:
        urllib.request.urlretrieve(url, zip_path)
        print('Шрифты загружены успешно')
        
        print('Распаковка шрифтов...')
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(fonts_dir)
        
        # Копируем нужные шрифты в корень папки fonts
        ttf_dir = os.path.join(fonts_dir, 'dejavu-fonts-ttf-2.37', 'ttf')
        if os.path.exists(ttf_dir):
            for font_file in ['DejaVuSans.ttf', 'DejaVuSans-Bold.ttf', 'DejaVuSans-Oblique.ttf']:
                src = os.path.join(ttf_dir, font_file)
                dst = os.path.join(fonts_dir, font_file)
                if os.path.exists(src):
                    import shutil
                    shutil.copy(src, dst)
                    print(f'Скопирован {font_file}')
        
        # Удаляем zip файл
        os.remove(zip_path)
        print('Шрифты установлены успешно!')
        
    except Exception as e:
        print(f'Ошибка при загрузке шрифтов: {e}')
        print('Попробуйте загрузить шрифты вручную с https://dejavu-fonts.github.io/')

if __name__ == '__main__':
    download_fonts()