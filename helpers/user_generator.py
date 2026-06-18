import uuid


def generate_user_data():
    unique = str(uuid.uuid4())[:8]

    return {
        "email": f"test_{unique}@mail.ru",
        "password": "Password123",
        "name": f"user_{unique}"
    }
    