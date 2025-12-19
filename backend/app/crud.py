USERS = []

def get_user(username: str):
    for user in USERS:
        if user["username"] == username:
            return user
    return None

def create_user(user: dict):
    USERS.append(user)
