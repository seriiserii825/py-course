def has_digit(string):
    return any(i.isdigit() for i in string)


def check_password(password):
    if (len(password)) < 8:
        return "too weak"
    elif has_digit(password):
        return "ok"
    else:
        return "No digits"


print(f'{check_password("some")}: check_password("some")')
print(f'{check_password("mynewpassword")}: check_password("mynewpassword")')
print(f'{check_password("very43goodpass")}: check_password("very43goodpass")')
