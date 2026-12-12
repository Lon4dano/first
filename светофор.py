while True:
    username=input("введите цвет светофора на данный момент:")
    if username=="зеленый":
        print("идите")
        break
    elif username=="желтый":
        print("приготовься")
    elif username=="красный":
        print("стой")
    else:
        print("тут такого нет")

