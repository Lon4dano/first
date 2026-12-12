def check_password(password):
    if len(password) < 8:
        return "слишком короткий!"
    else:
        return"надежный пароль"
user_password =input("придумайте пароль:")
result = check_password(user_password)
print(result)