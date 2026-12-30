is_logged_in = False
is_admin = True

if is_logged_in and is_admin:
    print("Dashboard")
elif is_logged_in and not is_admin:
    print("Access denied")
else:
    print("Login")
