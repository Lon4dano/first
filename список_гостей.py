guests=("дима", "сергей", "анна")
name=input("введите имя пользователя: ")
if name in guests:
    print(f"добро пожаловать {name} ")
else:
    print("вы не в списке гостей")