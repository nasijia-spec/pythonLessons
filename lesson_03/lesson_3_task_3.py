from Address import Address
from Mailing import Mailing

to_Address = Address("142100", "Подольск", "ул. Ленина", "15", "42")
from_Address = Address("101000", "Москва", "ул. Тверская", "1", "1")

my_mailing = Mailing(
    to_address=to_Address,
    from_address=from_Address,
    cost=450,
    track="RA123456789RU",
)

print(
    f"Отправление {my_mailing.track} "
    f"из {my_mailing.from_address.index}, {my_mailing.from_address.city}, "
    f"{my_mailing.from_address.street}, {my_mailing.from_address.house} - "
    f"{my_mailing.from_address.apartment} "
    f"в {my_mailing.to_address.index}, {my_mailing.to_address.city}, "
    f"{my_mailing.to_address.street}, {my_mailing.to_address.house} - "
    f"{my_mailing.to_address.apartment}. "
    f"Стоимость {my_mailing.cost} рублей."
)
