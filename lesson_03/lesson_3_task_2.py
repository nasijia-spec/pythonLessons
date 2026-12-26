# lesson_3_task_2.py
from smartphone import Smartphone

catalog = [
    Smartphone("Huawei", "Nowa 14", "+79123456781"),
    Smartphone("Doogee", "W30", "+71114567892"),
    Smartphone("Xiaomi", "Redmi Note 13", "+79366678903"),
    Smartphone("Cubot", "KingKong 8", "+79456111114"),
    Smartphone("Umidigi", "Bizon 2", "+79568888825"),
]

for phone in catalog:
    print(f"{phone.brand} - {phone.model}. {phone.phone_number}")
