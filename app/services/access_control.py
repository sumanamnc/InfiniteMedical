def check_access(user_role: str):

    if user_role not in ["doctor", "admin"]:
        raise PermissionError("Unauthorized user ❌")

    return True
