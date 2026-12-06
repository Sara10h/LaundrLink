
import json
import hashlib
import secrets
from pathlib import Path
import streamlit as st

DATA_DIR = Path(__file__).parent / "data"
USER_FILE = DATA_DIR / "users.json"


def baca_users():
    DATA_DIR.mkdir(exist_ok=True)
    if not USER_FILE.exists():
        USER_FILE.write_text("{}", encoding="utf-8")
    return json.loads(USER_FILE.read_text(encoding="utf-8"))


def simpan_users(users):
    DATA_DIR.mkdir(exist_ok=True)
    USER_FILE.write_text(
        json.dumps(users, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )


def hash_password(password, salt=None):
    salt = salt or secrets.token_hex(16)
    hasil = hashlib.pbkdf2_hmac(
        "sha256", password.encode(), salt.encode(), 200000
    ).hex()
    return salt, hasil


def daftar_pengguna(email, password, nama, role="customer"):
    users = baca_users()
    email = email.strip().lower()

    if email in users:
        raise Exception("Email sudah terdaftar.")

    if role not in ("customer", "owner"):
        role = "customer"

    salt, hashed = hash_password(password)

    users[email] = {
        "id": secrets.token_hex(12),
        "email": email,
        "name": nama.strip(),
        "role": role,
        "lid": None,
        "salt": salt,
        "password": hashed
    }

    simpan_users(users)
    return users[email]


def login_pengguna(email, password):
    users = baca_users()
    email = email.strip().lower()
    user = users.get(email)

    if not user:
        raise Exception("Email belum terdaftar.")

    _, hashed = hash_password(password, user["salt"])

    if hashed != user["password"]:
        raise Exception("Password salah.")

    st.session_state["laundrlink_user"] = {
        "id": user["id"],
        "email": user["email"],
        "name": user["name"],
        "role": user["role"],
        "lid": user.get("lid")
    }

    return user


def logout_pengguna():
    st.session_state.pop("laundrlink_user", None)


def pengguna_saat_ini():
    return st.session_state.get("laundrlink_user")
