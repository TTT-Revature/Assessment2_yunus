import re
from audit_data import users, log_lines
from datetime import datetime, timedelta
from passwordcheck import check_password
#3. Brute force
def detect_brute_force(logs):
    failed_users = {}
    for log in logs:
        if log["event"] == "LOGIN_FAIL":
            user = log["user"]
            if user not in failed_users:
                failed_users[user] = []
            failed_users[user].append(log["time"])

    for user, times in failed_users.items():
        times.sort()
        for i in range(len(times)):
            count = 0
            for j in range(i, len(times)):
                if times[j] - times[i] <= timedelta(seconds=60):
                    count += 1
            if count >= 3:
                last_failure = times[i + count - 1]
                success = False
                for log in logs:
                    if (log["user"] == user
                        and log["event"] == "LOGIN_OK"
                        and last_failure < log["time"]
                        and log["time"] - last_failure <= timedelta(minutes=5)):
                        success = True
                print("Brute force detected:", user)
                print("Successful login after failure:", success)
                break
