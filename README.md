# 📊 Practical 9 — Publishing Analytics

Практична робота 9 з курсу **«Бази даних»**.  
Обробка та візуалізація даних із MySQL бази `publishing` засобами Python.

## Структура проєкту

```
practical_9/
├── main.py            # Головний скрипт (всі 7 задач)
├── requirements.txt   # Залежності
├── .env               # Налаштування підключення до БД (не комітити!)
├── .env.example       # Шаблон для .env
├── .gitignore
├── data/              # CSV-результати (генеруються автоматично)
└── figs/              # PNG-графіки (генеруються автоматично)
```

## Задачі

| # | Назва | Результат |
|---|-------|-----------|
| 1 | Імпорт таблиць у pandas | Вивід shape таблиць |
| 2 | Об'єднання таблиць | `data/sales_data.csv` |
| 3 | Дохід по книгах | `figs/revenue_by_book.png` |
| 4 | Динаміка продажів | `figs/revenue_by_date.png` |
| 5 | Ключові показники (KPI) | `data/kpi.csv` |
| 6 | Топ-жанри за виручкою | `figs/genre_revenue.png` |
| 7 | Pareto 80/20 | `figs/pareto_books.png` |

## Швидкий старт

### 1. Клонуй репозиторій

```bash
git clone <repo-url>
cd practical_9
```

### 2. Створи та активуй віртуальне середовище

```bash
# Windows (PowerShell)
python -m venv venv
venv\Scripts\Activate.ps1

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Встанови залежності

```bash
pip install -r requirements.txt
```

### 4. Налаштуй підключення до бази даних

Скопіюй `.env.example` → `.env` і вкажи свої дані:

```bash
copy .env.example .env   # Windows
cp .env.example .env     # macOS/Linux
```

Відредагуй `.env`:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=твій_пароль
DB_NAME=publishing
```

### 5. Переконайся, що БД готова

```sql
USE publishing;
SHOW TABLES;
SELECT COUNT(*) FROM Books;
```

### 6. Запусти скрипт

```bash
python main.py
```

## Технології

- **Python 3.10+**
- **pandas** — обробка та аналіз даних
- **SQLAlchemy + PyMySQL** — підключення до MySQL
- **matplotlib** — побудова графіків
- **python-dotenv** — завантаження змінних середовища з `.env`
