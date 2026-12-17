import re
from audit_data import users, log_lines
#1. password policy
def check_password(username, password):
    errors = []
    if len(password) < 10:
        errors.append("Password must have 10 characters")
    if not re.search(r"[A-Z]", password):
        errors.append("Missing uppercase letter")
    if not re.search(r"[a-z]", password):
        errors.append("Missing lowercase letter")
    if not re.search(r"[0-9]", password):
        errors.append("Missing number")
    if not re.search(r"[!@#$%^&*]", password):
        errors.append("Missing special character")
    if username.lower() in password.lower():
        errors.append("Password contains username")
    return errors