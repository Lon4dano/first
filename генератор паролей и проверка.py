def check_password(password):
    if len(password)<8:
        return "короткий"
    else:
        return "надежный"
def generate_info(name):
    return f"пользователь {name} зарегестрирован"
user_name=input("Введите имя:")
print(generate_info(user_name))
user_pass=input("Введите пароль:")
print(check_password(user_pass))