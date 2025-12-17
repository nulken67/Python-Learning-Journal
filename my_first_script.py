import math
print("Тригонометрический калькулятор")
print("Выберите тригонометрическую функцию: sin, cos, tg, ctg")
func = input("Введите функцию: ")

angle = float(input("Введите угол в градусах: "))
radians = math.radians(angle)

if func == "sin":
    result = math.sin(radians)
elif func == "cos":
    result = math.cos(radians)
elif func == "tg":
    result = math.tan(radians)
elif func == "ctg":
    result = 1 / math.tan(radians)
else:
    result = "Неизвестная функция"

print("Результат:", result)


