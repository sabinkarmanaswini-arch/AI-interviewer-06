import hashlib
import hmac
import os
import re
import secrets
import sqlite3
from pathlib import Path


PASSWORD_ITERATIONS = 600_000
PASSWORD_MIN_LENGTH = 8
PASSWORD_MAX_LENGTH = 256
NAME_MAX_LENGTH = 80
EMAIL_PATTERN = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")


# Find the persistent account database path.
def _database_path(database_path=None):
    configured_path = database_path or os.getenv("AUTH_DB_PATH")
    if configured_path:
        return Path(configured_path).expanduser().resolve()
    return Path.home() / ".ai_interviewer" / "accounts.sqlite3"


# Open the account database and ensure that its table exists.
def _connect(database_path=None):
    path = _database_path(database_path)
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    connection = sqlite3.connect(str(path), timeout=10)
    try:
        connection.execute("PRAGMA busy_timeout = 10000")
        if os.name != "nt":
            os.chmod(path, 0o600)
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                email TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        connection.commit()
    except (OSError, sqlite3.Error):
        connection.close()
        raise
    return connection


# Validate and normalize the email address used as the account ID.
def _normalize_email(email):
    normalized = email.strip().lower()
    if len(normalized) > 254 or not EMAIL_PATTERN.fullmatch(normalized):
        raise ValueError("Enter a valid email address.")
    return normalized


# Derive a salted password hash suitable for storing in the account database.
def _hash_password(password):
    salt = secrets.token_bytes(16)
    password_bytes = password.encode("utf-8")
    digest = hashlib.pbkdf2_hmac(
        "sha256", password_bytes, salt, PASSWORD_ITERATIONS
    )
    return "pbkdf2_sha256${}${}${}".format(
        PASSWORD_ITERATIONS, salt.hex(), digest.hex()
    )


# Verify a password against the stored PBKDF2 hash.
def _verify_password(password, encoded_hash):
    try:
        algorithm, rounds_text, salt_text, expected_digest = encoded_hash.split("$")
        rounds = int(rounds_text)
        if algorithm != "pbkdf2_sha256" or not 100_000 <= rounds <= 1_000_000:
            return False
        actual_digest = hashlib.pbkdf2_hmac(
            "sha256", password.encode("utf-8"), bytes.fromhex(salt_text), rounds
        ).hex()
    except (AttributeError, TypeError, ValueError):
        return False
    return hmac.compare_digest(actual_digest, expected_digest)


# Create an account and return False when its email address already exists.
def create_account(email, name, password, database_path=None):
    normalized_email = _normalize_email(email)
    clean_name = name.strip()
    if not clean_name or len(clean_name) > NAME_MAX_LENGTH:
        raise ValueError("Enter your name using 1 to 80 characters.")
    if len(password) < PASSWORD_MIN_LENGTH:
        raise ValueError("Your password must be at least 8 characters.")
    if len(password) > PASSWORD_MAX_LENGTH:
        raise ValueError("Your password must be 256 characters or fewer.")

    connection = _connect(database_path)
    try:
        with connection:
            existing = connection.execute(
                "SELECT 1 FROM users WHERE email = ?", (normalized_email,)
            ).fetchone()
            if existing:
                return False
            cursor = connection.execute(
                """
                INSERT INTO users (email, name, password_hash) VALUES (?, ?, ?)
                ON CONFLICT(email) DO NOTHING
                """,
                (normalized_email, clean_name, _hash_password(password)),
            )
        return cursor.rowcount == 1
    finally:
        connection.close()


# Return the account profile only when the email and password both match.
def authenticate(email, password, database_path=None):
    try:
        normalized_email = _normalize_email(email)
    except ValueError:
        return None
    if not isinstance(password, str) or len(password) > PASSWORD_MAX_LENGTH:
        return None

    connection = _connect(database_path)
    try:
        row = connection.execute(
            "SELECT name, password_hash FROM users WHERE email = ?",
            (normalized_email,),
        ).fetchone()
    finally:
        connection.close()

    if row is None or not _verify_password(password, row[1]):
        return None
    return {"email": normalized_email, "name": row[0]}
