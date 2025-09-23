import hashlib
import json
import re
import os

USER_DB_FILE = 'user_db.json'

def hash_password(password, salt):
    # combine salt and password then encode to bytes for hash
    password_salt = password.encode('utf-8') + salt

    hashed_password = hashlib.sha256(password_salt).hexdigest()
    return hashed_password

def load_users():
    # load users from json, return empty if not exists
    try:
        with open(USER_DB_FILE, 'r') as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_users(users):
    with open(USER_DB_FILE, 'w') as file:
        json.dump(users, file, indent=4)


def is_password_strong(password):
    # verify if password meets minimum security criteria using regular expressions
    if (len(password) < 8):
        return False, "La contraseña debe tener al menos 8 caracteres."
    if not re.search(r"[A-Z]", password):
        return False, "La contraseña debe contener al menos una letra mayúscula."
    if not re.search(r"[a-z]", password):
        return False, "La contraseña debe contener al menos una letra minúscula."
    if not re.search(r"\d", password):
        return False, "La contraseña debe contener al menos un número."
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        return False, "La contraseña debe contener al menos un carácter especial."
    return True, ""


    