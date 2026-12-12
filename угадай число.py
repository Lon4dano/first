while True:
       try:
        numbers=int(input("угадайте число:"))
       except ValueError:
           print("Введите число цифрой")
           continue
       if numbers==7:
           print("правильно!")
           break
       elif numbers>7:
           print("меньше")
       elif numbers<7:
           print("больше")
       else:
           print("так ну помочь не можем")

