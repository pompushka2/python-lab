import numpy as np


students=[
    "Гурский Андрей", "Макуркин Богдан", "Банчук Роман", "Мурков Илья",
    "Марко Никита", "Мирчук Илья", "Комалов Иван", "Азарчик Каролина",
    "Тихонова Анна","Глебко Арина", "Радикеч Миша", "Лопухов Тарас",
    "Пахомов Миша","Аксенов Ярик", "Галкин Саша", "Маляр Саша",
    "Шошина Александра","Ясюк Антон", "Кивель Костя", "Липский Леша",
    "Радьков Егор", "Станислав Музыка", "Барановский Вадим", "Сыса Дмитрий",
    "Приставка Костя"
]


obj=[
    "Физкультура",
    "Музыка",
    "Танцы",
    "Рэп",
    "вайбкодинг"
]


grades = np.array([
    [9, 10, 8, 9, 8],
    [10, 10, 10, 10, 8],
    [6, 7, 8, 7, 6],
    [10, 9, 9, 10, 9],
    [8, 7, 6, 8, 7],
    [5, 6, 5, 7, 6],
    [9, 9, 8, 8, 9],
    [7, 6, 7, 8, 7],
    [8, 9, 10, 9, 8],
    [6, 5, 7, 6, 7],
    [9, 8, 9, 10, 9],
    [5, 7, 6, 6, 5],
    [8, 8, 7, 9, 8],
    [10, 10, 9, 9, 10],
    [7, 8, 7, 7, 8],
    [6, 6, 5, 8, 7],
    [9, 8, 9, 8, 9],
    [7, 7, 8, 6, 7],
    [8, 9, 8, 9, 8],
    [5, 6, 6, 5, 7],
    [9, 10, 10, 9, 9],
    [7, 8, 6, 7, 8],
    [8, 7, 9, 8, 9],
    [6, 7, 6, 7, 6],
    [10, 9, 10, 10, 9]
])


stud_average=np.mean(grades, axis=1)
print("Средний бал:")
for i in range(len(students)):
     print(f"{students[i]}-{stud_average[i]}")



best_stud=np.argmax(stud_average)
notbest=np.argmin(stud_average)

print("\nЛучший студент:")
print(f"{students[best_stud]} — {stud_average[best_stud]:.2f}")

print("\nХудший студент:")
print(f"{students[notbest]} — {stud_average[notbest]:.2f}")



ob_mark=np.mean(grades, axis=0)

print("\nСредний по предметам:")
for i in range(len(obj)):
    print(f"{obj[i]}-{ob_mark[i]}")

ez_mark=np.argmax(ob_mark)
har_mark=np.argmin(ob_mark)
print("\nСамый простой:")
print(obj[ez_mark])
print("\nСамый сложный:")
print(obj[har_mark])



scholarship_fund = 10000


scholarships = np.zeros(len(students), dtype=int)
scholarships[(stud_average >= 8) & (stud_average < 9)] = 300
scholarships[(stud_average >= 9) & (stud_average < 9.5)] = 500
scholarships[stud_average >= 9.5] = 700
total_scholarship = np.sum(scholarships)

print("\nРАСПРЕДЕЛЕНИЕ СТИПЕНДИАЛЬНОГО ФОНДА:")
print(f"Общий фонд: {scholarship_fund} рублей")

for i in range(len(students)):
    print(
        f"{students[i]} | "
        f"Средний балл: {stud_average[i]:.2f} | "
        f"Стипендия: {scholarships[i]} руб."
    )

print(f"\nВсего распределено: {total_scholarship} рублей")
print(f"Остаток фонда: {scholarship_fund - total_scholarship} рублей")

if total_scholarship <= scholarship_fund:
    print("Стипендиальный фонд распределён корректно.")
else:
    print("ВНИМАНИЕ: превышен размер стипендиального фонда!")







