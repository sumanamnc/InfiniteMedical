import time
from jose import jwt

payload = {
    "sub": "3",
    "exp": int(time.time()) + 3600
}

token = jwt.encode(payload, "super-secret-key", algorithm="HS256")
print(token)


print("\n===== JWT TOKEN =====")
print(token)
print("=====================\n")

