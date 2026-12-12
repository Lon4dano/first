black_list=["admin","hacker"]
while True:
    user=input("введите ваше имя:")
    if user=="выход":
       print("программа завершена")
       break
    elif user=="добавить":
        new_name=input("кого добавим?")
        black_list.append(new_name)
        print(f"пользователь {new_name} добавлен в чп")
    elif user in black_list:
        print(f"пользователь {user} в черном список")
    else:
     print("добро пожаловать")




