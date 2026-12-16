import bcrypt


def hash_password(password):
    password_bytes = password.encode('utf-8')
    generate_salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(password_bytes, generate_salt)
    return hashed.decode("utf-8")


def register_user(username, password):
    print(f"User '{username}' registered successfully.")
