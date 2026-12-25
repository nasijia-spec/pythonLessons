import math


def square(side):
    area = side * side
    if side != int(side):
        return math.ceil(area)
    return area


side = float(input("Введите длину стороны - "))
result = square(side)
print(result)
