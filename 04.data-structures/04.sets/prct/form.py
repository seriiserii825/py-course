form = {"name": "Ann", "phone": "111"}
print(f"{form}: form")
required_fields = {"name", "email", "city"}
print(f"{required_fields}: required_fields")

form_keys = set(form)
print(f"{form_keys}: form_keys")

missing_fields = required_fields - form_keys
print(f"{missing_fields}: missing_fields")
