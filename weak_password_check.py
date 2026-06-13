def check_password(password):

    weak_passwords = [

        "123456",
        "password",
        "admin",
        "qwerty"
    ]

    if password in weak_passwords:
        return True

    return False
