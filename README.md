# 🧪 Автоматизация тестирования Saucedemo

Проект автоматизации тестирования страницы логина сайта [https://www.saucedemo.com/](https://www.saucedemo.com/) с использованием Python, Playwright и Allure.

## 📋 Описание тестов

Проект включает 5 тестовых сценариев авторизации:

1. **test_successful_login_standard_user** - Успешный логин с пользователем `standard_user`
2. **test_login_with_wrong_password** - Логин с неверным паролем
3. **test_login_locked_out_user** - Логин заблокированного пользователя `locked_out_user`
4. **test_login_with_empty_fields** - Логин с пустыми полями (3 варианта)
5. **test_login_performance_glitch_user** - Логин пользователем `performance_glitch_user` с проверкой задержек

## 🏗️ Структура проекта

```
saucedemo-tests/
├── pages/                      # Page Object Model
│   ├── __init__.py
│   ├── base_page.py           # Базовый класс для всех страниц
│   ├── login_page.py          # Страница логина
│   └── inventory_page.py      # Страница каталога товаров
├── tests/                      # Тесты
│   ├── __init__.py
│   └── test_login.py          # Тесты авторизации
├── utils/                      # Утилиты
│   ├── __init__.py
│   └── config.py              # Конфигурация
├── allure-results/            # Результаты тестов для Allure (создается автоматически)
├── allure-report/             # HTML отчет Allure (создается автоматически)
├── conftest.py                # Конфигурация pytest и фикстуры
├── pytest.ini                 # Настройки pytest
├── requirements.txt           # Python зависимости
├── Dockerfile                 # Docker конфигурация
└── README.md                  # Документация
```

## 🚀 Установка и запуск

### Вариант 1: Локальный запуск

#### Предварительные требования
- Python 3.10+
- pip

#### Шаги установки

1. **Клонировать репозиторий**
```bash
git clone <repository_url>
cd saucedemo-tests
```

2. **Создать виртуальное окружение**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. **Установить зависимости**
```bash
pip install -r requirements.txt
```

4. **Установить браузеры для Playwright**
```bash
playwright install chromium
```

#### Запуск тестов

**Запуск всех тестов:**
```bash
pytest tests/
```

**Запуск с подробным выводом:**
```bash
pytest tests/ -v
```

**Запуск конкретного теста:**
```bash
pytest tests/test_login.py::TestLogin::test_successful_login_standard_user -v
```

**Запуск с генерацией Allure отчета:**
```bash
pytest tests/ --alluredir=allure-results
```

#### Просмотр Allure отчета

1. **Установить Allure (если еще не установлен)**

**Mac:**
```bash
brew install allure
```

**Linux:**
```bash
sudo apt-add-repository ppa:qameta/allure
sudo apt-get update
sudo apt-get install allure
```

**Windows:**
- Скачать с [официального сайта](https://docs.qameta.io/allure/#_installing_a_commandline)

2. **Сгенерировать и открыть отчет:**
```bash
allure serve allure-results
```

Или создать статический HTML отчет:
```bash
allure generate allure-results -o allure-report --clean
allure open allure-report
```

---

### Вариант 2: Запуск в Docker

#### Предварительные требования
- Docker

#### Шаги запуска

1. **Клонировать репозиторий**
```bash
git clone <repository_url>
cd saucedemo-tests
```

2. **Собрать Docker образ**
```bash
docker build -t saucedemo-tests .
```

3. **Запустить тесты в контейнере**
```bash
docker run --rm saucedemo-tests
```

4. **Запустить тесты и сохранить результаты Allure**
```bash
docker run --rm -v $(pwd)/allure-results:/app/allure-results saucedemo-tests
```

Для Windows PowerShell:
```powershell
docker run --rm -v ${PWD}/allure-results:/app/allure-results saucedemo-tests
```

5. **После запуска просмотреть отчет:**
```bash
allure serve allure-results
```

---

## 📊 Примеры команд

### Запуск тестов с различными опциями

```bash
# Запуск в headful режиме (с видимым браузером)
pytest tests/ --headed

# Запуск с остановкой на первой ошибке
pytest tests/ -x

# Запуск с показом print()
pytest tests/ -s

# Запуск только критических тестов
pytest tests/ -m critical

# Параллельный запуск (требует pytest-xdist)
pip install pytest-xdist
pytest tests/ -n auto
```

## 🔧 Технологии

- **Python 3.10** - язык программирования
- **Playwright** - фреймворк для автоматизации браузера
- **Pytest** - фреймворк для тестирования
- **Allure** - инструмент для создания отчетов
- **Docker** - контейнеризация
- **Page Object Model** - паттерн проектирования

## ✅ Что проверяют тесты

### Тест 1: Успешный логин
- ✓ Корректность URL после логина
- ✓ Отображение контейнера инвентаря
- ✓ Отображение списка товаров
- ✓ Наличие корзины и бургер-меню
- ✓ Корректность заголовка страницы
- ✓ Наличие товаров на странице

### Тест 2: Неверный пароль
- ✓ Отображение сообщения об ошибке
- ✓ Корректность текста ошибки
- ✓ Отсутствие перехода на другую страницу

### Тест 3: Заблокированный пользователь
- ✓ Отображение сообщения о блокировке
- ✓ Корректность текста ошибки
- ✓ Отсутствие доступа к системе

### Тест 4: Пустые поля
- ✓ Валидация пустого username
- ✓ Валидация пустого password
- ✓ Валидация обоих пустых полей
- ✓ Корректность сообщений валидации

### Тест 5: Performance glitch user
- ✓ Успешная авторизация несмотря на задержки
- ✓ Корректность URL
- ✓ Загрузка всех элементов страницы
- ✓ Работоспособность с увеличенными таймаутами

## 📝 Учетные данные

```python
USERNAME: standard_user
PASSWORD: secret_sauce

USERNAME: locked_out_user
PASSWORD: secret_sauce

USERNAME: performance_glitch_user
PASSWORD: secret_sauce
```

## 🐛 Troubleshooting

### Ошибка "Playwright not installed"
```bash
playwright install chromium
```

### Ошибка Docker на Windows
Убедитесь, что Docker Desktop запущен и используйте PowerShell или Git Bash

### Браузер не запускается в Docker
Проверьте, что используете флаг `--no-sandbox` (уже добавлен в conftest.py)

### Allure command not found
Установите Allure согласно инструкциям выше для вашей ОС

## 📧 Контакты

Если возникли вопросы по проекту - создайте Issue в репозитории.

---

**Автор:** Даниэль  
**Дата:** 2025  
**Версия:** 1.0.0