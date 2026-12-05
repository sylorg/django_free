# Пустой проект Django

Стартовый проект на Django 5.2 с базой SQLite. При запуске по адресу `/` открывается стандартная приветственная страница Django. Проект проверен на Windows с Python 3.14.

## Установка на Windows

1. Установите Python 3.14 и Git. При установке Python включите опцию **Add python.exe to PATH**.
2. Распакуйте ZIP и откройте PowerShell в папке с `manage.py`. Если скачиваете проект через Git, скопируйте адрес из меню **Code → HTTPS** на странице репозитория и выполните `git clone <URL> django-starter`, затем `cd django-starter`.
3. Создайте виртуальное окружение и установите зависимости.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Запуск и проверка

В папке с файлом `manage.py` примените миграции, проверьте настройки и запустите сервер разработки.

```powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py runserver
```

Команда `check` должна вывести `System check identified no issues`. Откройте [стартовую страницу](http://127.0.0.1:8000/) в браузере. На ней появится сообщение “The install worked successfully! Congratulations!”. Чтобы остановить сервер, нажмите **Ctrl+C**.

## Открытие в PyCharm

Через **File → Open** откройте папку с `manage.py`. В настройках проекта выберите интерпретатор `.venv\Scripts\python.exe`. Команды запуска можно выполнять во встроенном терминале.
