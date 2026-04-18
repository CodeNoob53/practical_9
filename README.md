# Practical 9 — Publishing Analytics

![Python](https://img.shields.io/badge/Python-3.13-3776AB?style=flat-square&logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-3.0.2-150458?style=flat-square&logo=pandas&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-8.0+-4479A1?style=flat-square&logo=mysql&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-2.0.49-red?style=flat-square)
![matplotlib](https://img.shields.io/badge/matplotlib-3.10.8-11557C?style=flat-square)
![Streamlit](https://img.shields.io/badge/Streamlit-1.56.0-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![License](https://img.shields.io/badge/license-MIT-green?style=flat-square)

> Практична робота №9 з курсу **«Бази даних»** — обробка та візуалізація даних із MySQL-бази `publishing` засобами Python.  
> Повне завдання: [Google Docs](https://docs.google.com/document/d/1y1qyaekRgqTyRdVkc2VlQF8_JRF2-vaM3bCG3PIKDgM/edit?usp=sharing)

---

## Зміст

- [Про проєкт](#про-проєкт)
- [Структура](#структура)
- [Задачі](#задачі)
- [Швидкий старт](#швидкий-старт)
- [Змінні середовища](#змінні-середовища)
- [Streamlit-інтерфейс](#streamlit-інтерфейс)
- [Технології](#технології)

---

## Про проєкт

Скрипт підключається до бази даних `publishing` (MySQL 8.0+), імпортує таблиці через **pandas**, виконує аналіз продажів, будує графіки та зберігає результати. Задача 9 — веб-інтерфейс на **Streamlit** з фільтрами, KPI-метриками та інтерактивними графіками.

**База даних** містить таблиці: `Books`, `Authors`, `Orders`, `OrderItem`, `Employees`, `Contracts`.

---

## Структура

```
practical_9/
├── main.py              # Задачі 1–8 (ETL + аналітика + графіки)
├── app.py               # Задача 9 — Streamlit веб-інтерфейс
├── requirements.txt     # Залежності Python
├── .env                 # Конфігурація підключення до БД (не комітити!)
├── .env.example         # Шаблон .env
├── .gitignore
├── data/                # CSV-результати (генеруються автоматично)
│   ├── sales_data.csv
│   ├── kpi.csv
│   ├── genre_revenue.csv
│   ├── book_pareto.csv
│   └── genre_year_heatmap.csv
└── figs/                # PNG-графіки (генеруються автоматично)
    ├── revenue_by_book.png
    ├── revenue_by_month.png
    ├── genre_revenue.png
    ├── pareto_books.png
    └── genre_year_heatmap.png
```

---

## Задачі

| # | Назва | Артефакт |
|:-:|-------|----------|
| 1 | Імпорт таблиць у pandas | вивід `shape` у консоль |
| 2 | Об'єднання таблиць (JOIN) + колонка `Revenue` | `data/sales_data.csv` |
| 3 | Бар-чарт — дохід по книгах | `figs/revenue_by_book.png` |
| 4 | Лінійний графік — динаміка продажів за датами | `figs/revenue_by_month.png` |
| 5 | KPI: кількість замовлень, одиниць, загальний та середній дохід | `data/kpi.csv` |
| 6 | Горизонтальний бар-чарт — топ-жанри за виручкою | `figs/genre_revenue.png` + `data/genre_revenue.csv` |
| 7 | Діаграма Pareto 80/20 — топ-книги | `figs/pareto_books.png` + `data/book_pareto.csv` |
| 8 | Heatmap «жанр × рік видання» | `figs/genre_year_heatmap.png` + `data/genre_year_heatmap.csv` |
| 9 | Streamlit веб-інтерфейс з KPI та графіками | `app.py` → `http://localhost:8501` |

---

## Швидкий старт

### 1. Клонуй репозиторій

```bash
git clone <repo-url>
cd practical_9
```

### 2. Створи та активуй віртуальне середовище

```bash
# Windows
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

### 4. Налаштуй `.env`

```bash
copy .env.example .env   # Windows
cp .env.example .env     # macOS / Linux
```

### 5. Переконайся, що БД готова

```sql
USE publishing;
SHOW TABLES;
-- очікувані таблиці: Authors, Books, Employees, Orders, OrderItem, Contracts
```

### 6. Запусти аналітичний скрипт (задачі 1–8)

```bash
python main.py
```

Успішний старт:

```
OK: 2025-11-07 08:24:28
Книги: (13, 5)
Замовлення: (11, 4)
Позиції замовлень: (12, 5)
...
```

### 7. Запусти веб-інтерфейс (задача 9)

```bash
venv\Scripts\python -m streamlit run app.py
```

Відкриється браузер на `http://localhost:8501`.  
У лівій панелі введи дані підключення та натисни **🔌 Підключитись**.

---

## Змінні середовища

Файл `.env` (не комітити — додано до `.gitignore`):

| Змінна | За замовчуванням | Опис |
|--------|-----------------|------|
| `DB_HOST` | `localhost` | Хост MySQL-сервера |
| `DB_PORT` | `3306` | Порт |
| `DB_USER` | `root` | Користувач БД |
| `DB_PASSWORD` | — | Пароль |
| `DB_NAME` | `publishing` | Назва бази даних |

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=publishing
```

---

## Streamlit-інтерфейс

Задача 9 реалізована як окремий веб-застосунок (`app.py`):

- **Підключення** до MySQL через sidebar (host, port, user, password, database)
- **Фільтр за датою** — глобальний для всіх розрахунків
- **Вкладка KPI** — 4 метрики + зведена таблиця замовлень + експорт CSV
- **Вкладка Візуалізації** — три графіки на вибір:
  - Топ жанри (виручка)
  - Динаміка продажів по місяцях
  - Правило Парето 80/20 по книгах

---

## Технології

| Інструмент | Версія | Призначення |
|-----------|--------|-------------|
| Python | 3.13 | Мова програмування |
| pandas | 3.0.2 | Обробка та аналіз даних |
| SQLAlchemy | 2.0.49 | ORM / підключення до MySQL |
| PyMySQL | 1.1.2 | MySQL-драйвер для Python |
| matplotlib | 3.10.8 | Побудова графіків |
| seaborn | 0.13.2 | Heatmap (задача 8) |
| Streamlit | 1.56.0 | Веб-інтерфейс (задача 9) |
| python-dotenv | 1.2.2 | Завантаження `.env` змінних |
