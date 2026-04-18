# ===============================
# Практична робота 9
# Обробка та візуалізація даних засобами Python
# База даних: publishing | MySQL 8.0+
# ===============================

import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

# ── Завантаження змінних середовища з .env ──────────────────────────────────
load_dotenv()

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_USER = os.getenv("DB_USER", "root")
DB_PASSWORD = os.getenv("DB_PASSWORD", "")
DB_NAME = os.getenv("DB_NAME", "publishing")

engine = create_engine(
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}?charset=utf8mb4"
)

# Перевірка підключення
with engine.connect() as conn:
    now = conn.execute(text("SELECT NOW()")).scalar()
    print("OK:", now)

# ── Задача 1. Імпорт таблиць у pandas ───────────────────────────────────────
print("\n" + "=" * 60)
print("  Задача 1. Імпорт таблиць у pandas")
print("=" * 60)
books     = pd.read_sql("SELECT * FROM Books",     engine)
orders    = pd.read_sql("SELECT * FROM Orders",    engine)
orderitem = pd.read_sql("SELECT * FROM OrderItem", engine)

print("Книги:", books.shape)
print("Замовлення:", orders.shape)
print("Позиції замовлень:", orderitem.shape)

# ── Задача 2. Об'єднання таблиць ────────────────────────────────────────────
print("\n" + "=" * 60)
print("  Задача 2. Об'єднання таблиць")
print("=" * 60)
df = (
    orderitem
    .merge(orders, on="OrderID", how="left")
    .merge(books,  on="BookID",  how="left")
    .copy()
)
df.loc[:, "Revenue"]   = df["Quantity"] * df["UnitPrice"]
df.loc[:, "OrderDate"] = pd.to_datetime(df["OrderDate"])

print(df.head())

df.to_csv("data/sales_data.csv", index=False, encoding="utf-8")
print("Файл збережено: sales_data.csv")

# ── Задача 3. Дохід по книгах (бар-чарт) ────────────────────────────────────
print("\n" + "=" * 60)
print("  Задача 3. Дохід по книгах (бар-чарт)")
print("=" * 60)
top_books = (
    df.groupby("Title")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)
print(top_books)

plt.figure(figsize=(8, 5))
plt.bar(top_books["Title"], top_books["Revenue"], color="skyblue")
plt.title("Дохід по книгах", fontsize=14)
plt.xlabel("Назва книги")
plt.ylabel("Дохід (CHF)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig("figs/revenue_by_book.png", dpi=200)
plt.show()

# ── Задача 4. Динаміка продажів (лінійний графік) ───────────────────────────
print("\n" + "=" * 60)
print("  Задача 4. Динаміка продажів (лінійний графік)")
print("=" * 60)
print(df.head())

sales_by_date = (
    df.groupby("OrderDate")["Revenue"]
    .sum()
    .reset_index()
    .sort_values("OrderDate")
)
print(sales_by_date)

plt.figure(figsize=(8, 5))
plt.plot(
    sales_by_date["OrderDate"], sales_by_date["Revenue"],
    marker="o", color="teal", linewidth=2
)
plt.title("Динаміка продажів за датами", fontsize=14)
plt.xlabel("Дата замовлення")
plt.ylabel("Виручка (CHF)")
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.savefig("figs/revenue_by_month.png", dpi=200)
plt.show()
print("Графік збережено: revenue_by_month.png")

# ── Задача 5. Ключові показники KPI ─────────────────────────────────────────
print("\n" + "=" * 60)
print("  Задача 5. Ключові показники KPI")
print("=" * 60)

kpi = {
    "total_orders":    df["OrderID"].nunique(),
    "total_units":     int(df["Quantity"].sum()),
    "total_revenue":   float(df["Revenue"].sum()),
    "avg_order_value": float(df.groupby("OrderID")["Revenue"].sum().mean()),
}
kpi_series = pd.Series(kpi, name="Value")
kpi_series.to_csv("data/kpi.csv")

print("\nKPI (ключові показники):")
print(kpi_series)

# ── Задача 6. Топ-жанри за виручкою (горизонтальний бар-чарт) ───────────────
print("\n" + "=" * 60)
print("  Задача 6. Топ-жанри за виручкою")
print("=" * 60)
print(f"Таблиці завантажено: Books={books.shape}, Orders={orders.shape}, OrderItem={orderitem.shape}")

print("\nПерші рядки аналітичної таблиці:")
print(df.head())

genre_revenue = (
    df.groupby("Genre")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)

print("\nТоп жанри за виручкою:")
print(genre_revenue)

plt.figure(figsize=(8, 5))
plt.barh(genre_revenue["Genre"], genre_revenue["Revenue"], color="cornflowerblue")
plt.title("Топ-жанри за виручкою", fontsize=14)
plt.xlabel("Виручка (CHF)")
plt.ylabel("Жанр")
plt.gca().invert_yaxis()
plt.grid(axis="x", linestyle="--", alpha=0.6)
plt.tight_layout()
plt.savefig("figs/genre_revenue.png", dpi=200)
plt.show()

genre_revenue.to_csv("data/genre_revenue.csv", index=False)
print("\nРезультат збережено у файл genre_revenue.csv")

# ── Задача 7. Pareto 80/20 — Топ-книги ──────────────────────────────────────
print("\n" + "=" * 60)
print("  Задача 7. Pareto 80/20 — Топ-книги")
print("=" * 60)
print(f"Таблиці завантажено: Books={books.shape}, Orders={orders.shape}, OrderItem={orderitem.shape}")

print("\nПерші рядки аналітичної таблиці:")
print(df.head())

book_revenue = (
    df.groupby("Title")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)
book_revenue["CumulativeRevenue"] = book_revenue["Revenue"].cumsum()
book_revenue["CumulativePercent"] = (
    100 * book_revenue["CumulativeRevenue"] / book_revenue["Revenue"].sum()
)

print("\nТоп-книги з накопичувальним % доходу:")
print(book_revenue)

fig, ax1 = plt.subplots(figsize=(8, 5))

ax1.bar(book_revenue["Title"], book_revenue["Revenue"], color="skyblue")
ax1.set_xlabel("Назва книги")
ax1.set_ylabel("Виручка (CHF)", color="navy")
ax1.tick_params(axis="x", rotation=30)
ax1.grid(axis="y", linestyle="--", alpha=0.6)

ax2 = ax1.twinx()
ax2.plot(book_revenue["Title"], book_revenue["CumulativePercent"],
         color="orange", marker="o")
ax2.set_ylabel("Накопичувальний відсоток доходу (%)", color="darkorange")
ax2.axhline(80, color="red", linestyle="--", linewidth=1.5, label="80% межа")
ax2.legend(loc="lower right")

plt.title("Аналіз топ-книг (Pareto 80/20)", fontsize=14)
plt.tight_layout()
plt.savefig("figs/pareto_books.png", dpi=200)
plt.show()

book_revenue.to_csv("data/book_pareto.csv", index=False)
print("\nРезультати збережено у файл book_pareto.csv")

# ── Задача 8. Heatmap «жанр × рік видання» ──────────────────────────────────
print("\n" + "=" * 60)
print("  Задача 8. Heatmap «жанр × рік видання»")
print("=" * 60)
print(f"Завантажено: Books={books.shape}, Orders={orders.shape}, OrderItem={orderitem.shape}")

print("\nПерші рядки об'єднаної таблиці:")
print(df.head())

pivot = (df.groupby(["Genre", "PublishYear"])["Revenue"]
           .sum()
           .unstack(fill_value=0))

print("\nЗведена таблиця жанр × рік видання:")
print(pivot)

plt.figure(figsize=(8, 5))
sns.heatmap(pivot, annot=True, fmt=".0f", cmap="YlGnBu")
plt.title("Жанр × Рік видання (виручка)", fontsize=14)
plt.xlabel("Рік видання")
plt.ylabel("Жанр")
plt.tight_layout()
plt.savefig("figs/genre_year_heatmap.png", dpi=200)
plt.show()

pivot.to_csv("data/genre_year_heatmap.csv")
print("\nРезультати збережено у файл genre_year_heatmap.csv")
