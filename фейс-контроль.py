while True:
    try:
     age=int(input("покажите ваш паспорт и скажите возраст:"))
    except ValueError:
     print("ВВедите возраст цифрами")
     continue
    if age>=18 and age<=65:
        print("проходите")
        break
    elif age<18 and age>=0:
        print("так давай отсюдова")
    else:
        print("вы слишком стар а ну вон")
