def validate_name(name):
    if not isinstance(name, str):
        return False
    cleaned = name.strip()
    if len(cleaned) < 2:
        return False
    return all(ch.isalpha() or ch == " " for ch in cleaned)


def validate_email(email):
    if not isinstance(email, str):
        return False
    if " " in email or email.count("@") != 1:
        return False
    local, domain = email.split("@")
    if len(local) == 0:
        return False
    if "." not in domain:
        return False
    return not (domain.startswith(".") or domain.endswith("."))


def validate_age(age):
    if not isinstance(age, int):
        return False
    return 16 <= age <= 60
