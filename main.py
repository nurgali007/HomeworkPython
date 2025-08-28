#Базовый синтаксис if-elif-else
age = 25
if age < 18:
    print("Несовершеннолетний")
    print("Доступ ограничен")
elif age >= 18 and age < 65:
    print("Взрослый")
    print("Доступ разрешен")
else:
    print("Пенсионер")
    print("Специальный доступ")

#Результат: "Взрослый" и "Доступ разрешен"


for i in range(5):
    print(i) # Выведет числа от 0 до 4

fruits = ["яблоко", "банан", "апельсин"]
for fruit in fruits:
    print(fruit)

count = 0
while count < 5:
    print(count)
    count += 1 # Важно: не забывайте обновлять условие!