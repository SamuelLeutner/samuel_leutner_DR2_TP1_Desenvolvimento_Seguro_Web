from auth import get_password_hash

users_db = {
    "samuel": {
        "username": "samuel",
        "hashed_password": get_password_hash("senha123"),
        "role": "organizador",
        "mfa_enabled": False,
    },
    "admin": {
        "username": "admin",
        "hashed_password": get_password_hash("admin123"),
        "role": "admin",
        "mfa_enabled": True,
    },
    "parceiro": {
        "username": "parceiro",
        "hashed_password": get_password_hash("m2m_secret"),
        "role": "m2m",
        "mfa_enabled": False,
    },
}

eventos_db = [
    {
        "id": 1,
        "nome": "Workshop de Python",
        "data": "10/10/2026",
        "organizador": "samuel",
    },
    {
        "id": 2,
        "nome": "Semana de Segurança",
        "data": "15/11/2026",
        "organizador": "admin",
    },
]
