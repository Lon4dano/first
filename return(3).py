def shokolad():
    return "из шоколада"
def kakao():
    return " и какао"
def itog():
    name=shokolad()+kakao()
    return f"ваш напиток {name} готов"
print(itog())