# ===============================
# Практична робота 9
# Обробка та візуалізація даних засобами Python
# База даних: publishing | MySQL 8.0+
# ===============================

import os
import pandas as pd
import matplotlib.pyplot as plt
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
    print(f"✅ Підключено до MySQL. Час сервера: {now}")

# ── Задача 1. Імпорт таблиць у pandas ───────────────────────────────────────
print("\n" + "─" * 50)
print("Задача 1. Імпорт таблиць")
print("─" * 50)

books     = pd.read_sql("SELECT * FROM Books",     engine)
orders    = pd.read_sql("SELECT * FROM Orders",    engine)
orderitem = pd.read_sql("SELECT * FROM OrderItem", engine)

print(f"Книги:              {books.shape}")
print(f"Замовлення:         {orders.shape}")
print(f"Позиції замовлень:  {orderitem.shape}")

# ── Задача 2. Об'єднання таблиць ────────────────────────────────────────────
print("\n" + "─" * 50)
print("Задача 2. Об'єднання таблиць")
print("─" * 50)

df = (
    orderitem
    .merge(orders, on="OrderID", how="left")
    .merge(books,  on="BookID",  how="left")
)
df["Revenue"]   = df["Quantity"] * df["UnitPrice"]
df["OrderDate"] = pd.to_datetime(df["OrderDate"])

print(df.head())

df.to_csv("data/sales_data.csv", index=False, encoding="utf-8")
print("💾 Збережено: data/sales_data.csv")

# ── Задача 3. Дохід по книгах (бар-чарт) ────────────────────────────────────
print("\n" + "─" * 50)
print("Задача 3. Графік — дохід по книгах")
print("─" * 50)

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
print("💾 Збережено: figs/revenue_by_book.png")

# ── Задача 4. Динаміка продажів (лінійний графік) ───────────────────────────
print("\n" + "─" * 50)
print("Задача 4. Графік — динаміка продажів")
print("─" * 50)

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
plt.savefig("figs/revenue_by_date.png", dpi=200)
plt.show()
print("💾 Збережено: figs/revenue_by_date.png")

# ── Задача 5. Ключові показники KPI ─────────────────────────────────────────
print("\n" + "─" * 50)
print("Задача 5. KPI")
print("─" * 50)

kpi = {
    "total_orders":    df["OrderID"].nunique(),
    "total_units":     int(df["Quantity"].sum()),
    "total_revenue":   float(df["Revenue"].sum()),
    "avg_order_value": float(df.groupby("OrderID")["Revenue"].sum().mean()),
}
kpi_series = pd.Series(kpi, name="Value")
kpi_series.to_csv("data/kpi.csv")
print(kpi_series)
print("💾 Збережено: data/kpi.csv")

# ── Задача 6. Топ-жанри за виручкою (горизонтальний бар-чарт) ───────────────
print("\n" + "─" * 50)
print("Задача 6. Топ-жанри за виручкою")
print("─" * 50)

genre_revenue = (
    df.groupby("Genre")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .reset_index()
)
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
print("💾 Збережено: data/genre_revenue.csv / figs/genre_revenue.png")

# ── Задача 7. Pareto 80/20 — Топ-книги ──────────────────────────────────────
print("\n" + "─" * 50)
print("Задача 7. Pareto 80/20")
print("─" * 50)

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
print(book_revenue)

fig, ax1 = plt.subplots(figsize=(8, 5))

ax1.bar(book_revenue["Title"], book_revenue["Revenue"], color="skyblue")
ax1.set_xlabel("Назва книги")
ax1.set_ylabel("Виручка (CHF)", color="navy")
ax1.tick_params(axis="x", rotation=30)

ax2 = ax1.twinx()
ax2.plot(book_revenue["Title"], book_revenue["CumulativePercent"],
         color="orange", marker="o")
ax2.set_ylabel("Накопичувальний % доходу", color="darkorange")
ax2.axhline(80, color="red", linestyle="--", linewidth=1.5, label="80% межа")
ax2.legend(loc="lower right")

plt.title("Pareto 80/20 — Топ-книги", fontsize=14)
plt.tight_layout()
plt.savefig("figs/pareto_books.png", dpi=200)
plt.show()
print("💾 Збережено: figs/pareto_books.png")

print("\n✅ Всі задачі виконано!")
