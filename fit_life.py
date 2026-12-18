print("Приветствую Вас в вашем личном фитнес-трекере!")

water_ml_per_kg = 30
ml_in_liter = 1000

while True:
    try:
        user_name = input("Введите ваше имя: ")
        user_age = int(input("Введите ваш возраст: "))

        if user_age > 0 and user_name.isalpha():
            break

        print("Некорректно введено имя или возраст!")

    except ValueError:
        print("Ошибка ввода! Попробуйте ещё раз.")

user_name = user_name.title()

print(f"Приятно познакомиться, {user_name}!")

while True:
    try:
        user_weight = float(input("Введите ваш вес в кг: "))
        user_height = float(input("Введите ваш рост(например 1.90): "))

        if user_height > 0 and user_weight > 0:
            break

        print("Вес и рост должны быть больше нуля!")

    except ValueError:
        print("Введите корректные числовые значения!")

bmi = user_weight / (user_height ** 2)
water_l = user_weight * water_ml_per_kg / ml_in_liter

print(f"""
Ваш личный фитнес-отчёт:
Отчёт для пользователя: {user_name}
Возраст: {user_age}
ИМТ: {bmi:.1f}
Рекомендуемая норма воды: {water_l:.2f} л.

Расчёт окончен. Будьте здоровы!""")
