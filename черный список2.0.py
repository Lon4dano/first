banned_user = ("дима", "нигга", "белоснежка")
while True:
  user=input("введите ваше имя:")
  if user.isdigit():

    print("Введите корректно")
  elif user in banned_user:
    print(f"пользователь {user} заблокирован")
  else:
    print("добро пожаловать!")