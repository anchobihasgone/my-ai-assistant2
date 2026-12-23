import matplotlib.pyplot as plt
import pandas as pd

csv_content = """student,group,score,attendance
Иванов А.,Группа А,85,90
Петров Б.,Группа А,72,80
Сидорова В.,Группа А,94,95
Козлов Г.,Группа А,68,75
Смирнова Д.,Группа Б,91,98
Кузнецов Е.,Группа Б,78,85
Попова Ж.,Группа Б,88,92
Васильев З.,Группа Б,82,88
Соколова И.,Группа В,96,100
Михайлов К.,Группа В,74,82
Новикова Л.,Группа В,89,91
Федоров М.,Группа В,92,94
"""

with open("studentss.csv", "w", encoding="utf-8") as f:
    f.write(csv_content)

df = pd.read_csv("studentss.csv")

print("--- Первые строки таблицы ---")
print(df.head())
print("\n--- Структура данных ---")
df.info()

grouped = df.groupby("group")

score_stats = grouped["score"].agg(
    mean_score="mean", min_score="min", max_score="max", count_students="count"
)

attendance_mean = grouped["attendance"].mean().rename("mean_attendance")

summary = pd.concat([score_stats, attendance_mean], axis=1)

summary = summary.reset_index()

summary = summary.sort_values(by="mean_score", ascending=False)

print("\n--- Итоговый отчёт по группам ---")
print(summary)

summary.to_csv("group_summary.csv", index=False, encoding="utf-8-sig")

plt.figure(figsize=(8, 5))
plt.bar(
    summary["group"],
    summary["mean_score"],
    color=["#4C72B0", "#55A868", "#C44E52"],
)

plt.title("Средний балл по группам")
plt.xlabel("Группа")
plt.ylabel("Средний балл")
plt.grid(axis="y", linestyle="--", alpha=0.7)

plt.tight_layout()
plt.savefig("group_summary.png", dpi=150)
plt.close()

print("\nГотово! Файлы 'group_summary.csv' и 'group_summary.png' успешно созданы.")
