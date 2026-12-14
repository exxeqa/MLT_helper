def data_output(login, password, email_login, email_password):
    print(f"Логин от стим аккаунта : {login}\n"
          f"Пароль от стим аккаунта : {password}\n"
          f"Логин от почты : {email_login}\n"
          f"Пароль от почты : {email_password}")

def steam_data_struct():
    data = input("Please enter data which you want to structure | format (login:password:email_login:email_password)")
    data = data.split(":")
    login = data[0]
    password = data[1]
    email_login = data[2]
    email_password = data[3]
    data_output(login, password, email_login, email_password)