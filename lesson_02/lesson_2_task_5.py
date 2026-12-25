def month_to_season(month: int) -> str:
    if month in (12, 1, 2):
        return "Зима"
    elif month in (3, 4, 5):
        return "Весна"
    elif month in (6, 7, 8):
        return "Лето"
    elif month in (9, 10, 11):
        return "Осень"
    else:
        return "В году всего 12 месяцев"


user_input = input("Введите номер месяца: ")

month_number = int(user_input)

print(month_to_season(month_number))
