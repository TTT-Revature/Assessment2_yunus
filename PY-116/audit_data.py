#user pswd
users = {
    "arun": "Arun@2026!",
    "bhavya": "bhavya123",
    "chris": "Tr0ub4dor#Xyz",
    "deepa": "Deepa2026",
    "eshan": "E$h"}
#logs
log_lines = [
    "2026-12-16 09:00:05 LOGIN_FAIL user=arun ip=10.0.0.5",
    "2026-12-16 09:00:20 LOGIN_FAIL user=arun ip=10.0.0.5",
    "2026-12-16 09:00:41 LOGIN_FAIL user=arun ip=10.0.0.5",
    "2026-12-16 09:01:02 LOGIN_OK user=arun ip=10.0.0.5",
    "2026-12-16 09:15:10 LOGIN_FAIL user=deepa ip=172.16.4.9",
    "2026-12-16 09:15:30 LOGIN_FAIL user=chris ip=172.16.4.9",
    "2026-12-16 09:15:52 LOGIN_FAIL user=eshan ip=172.16.4.9",
    "2026-12-16 09:16:15 LOGIN_FAIL user=bhavya ip=172.16.4.9",
    "2026-12-16 09:30:00 LOGIN_OK user=chris ip=10.0.0.8",
    "2026-12-16 10:02:11 LOGIN_FAIL user=bhavya ip=10.0.0.9",
    "corrupted line without fields",
    "2026-12-16 10:45:00 LOGOUT user=chris ip=10.0.0.8",
    "2026-12-16 25:61:00 LOGIN_OK user=deepa ip=10.0.0.3"]