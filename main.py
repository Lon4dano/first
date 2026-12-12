name = input("Как тебя зовут? ")
age = int(input("Сколько тебе лет? "))

print(f"\nПривет, {name}!")

if age >= 18:
    print("Ты уже взрослый.")
else:
    print("Ты ещё ребёнок.")

print("\nТвои числа:")
for number in range(1, 6):
    print(number)

hobbies = ["игры", "программирование", "музыка"]
print("\nПримеры увлечений:", hobbies)