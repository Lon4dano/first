age=int(input("покажите ваш паспорт:"))
if age>=18 and age<=65:
    print("проходите")
elif age<18:
    print("вам нельзя")
else:
    print("вам положена скидка 300 руб")