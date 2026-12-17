import re
from audit_data import users, log_lines
from datetime import datetime, timedelta
from passwordcheck import check_password

#2. valid, rejected logs
def parse_logs(log_lines):
    valid_logs = []
    rejected_logs = []
    pattern = r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (LOGIN_FAIL|LOGIN_OK|LOGOUT) user=(\w+) ip=([\d.]+)"
    for line in log_lines:
        match = re.fullmatch(pattern, line)
        if not match:
            rejected_logs.append((line, "Invalid format"))
            continue
        time, event, user, ip = match.groups()
        try:
            time = datetime.strptime(time, "%Y-%m-%d %H:%M:%S")
            valid_logs.append({
                "time": time,
                "event": event,
                "user": user,
                "ip": ip})
        except ValueError:
            rejected_logs.append((line, "Invalid date or time"))
    return valid_logs, rejected_logs



# main function
def main():
    for username, password in users.items():
        result = check_password(username, password)
        if result:
            print(username, "Weak password:", result)
        else:
            print(username, "Strong password")
    valid_logs, rejected_logs = parse_logs(log_lines)
    print("Valid logs:", len(valid_logs))
    print("Rejected logs:", rejected_logs)
    
if __name__ == "__main__":
    main()





