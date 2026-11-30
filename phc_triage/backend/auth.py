"""
Sign up and sign in for the dashboard, so facility data, alert numbers and
the officer workflow are not open to anyone with the link.

Accounts live in data/users.json (passwords stored only as salted PBKDF2
hashes) and sign-in tokens in data/sessions.json, so a restart does not sign
everyone out. If IDON_SIGNUP_CODE is set in .env, new accounts need that
access code; otherwise anyone can create one.
"""

from __future__ import annotations

import hashlib
import hmac
import json
import os
import re
import secrets
import threading
import time
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

DATA_DIR = Path(__file__).parent / "data"
USERS_PATH = DATA_DIR / "users.json"
SESSIONS_PATH = DATA_DIR / "sessions.json"
SESSION_DAYS = 7
SIGNUP_CODE = os.environ.get("IDON_SIGNUP_CODE", "").strip()
_lock = threading.Lock()


class AuthError(Exception):
    """A sign-up or sign-in the user can fix (shown to them as is)."""


def _read(path: Path) -> dict:
    return json.loads(path.read_text()) if path.exists() else {}


def _write(path: Path, data: dict) -> None:
    DATA_DIR.mkdir(exist_ok=True)
    path.write_text(json.dumps(data, indent=2))


def _hash(password: str, salt: str) -> str:
    return hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), 200_000).hex()


def _clean_email(email: str) -> str:
    return (email or "").strip().lower()


def sign_up(name: str, email: str, password: str, code: str = "") -> dict:
    email = _clean_email(email)
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        raise AuthError("Enter a valid email address.")
    if len(password or "") < 8:
        raise AuthError("Use a password of at least 8 characters.")
    if SIGNUP_CODE and not hmac.compare_digest((code or "").strip(), SIGNUP_CODE):
        raise AuthError("That access code is not right.")
    with _lock:
        users = _read(USERS_PATH)
        if email in users:
            raise AuthError("An account with this email already exists. Sign in instead.")
        salt = secrets.token_hex(16)
        users[email] = {"name": (name or "").strip() or email.split("@")[0],
                        "salt": salt, "hash": _hash(password, salt), "created": time.time()}
        _write(USERS_PATH, users)
    return _new_session(email)


def sign_in(email: str, password: str) -> dict:
    email = _clean_email(email)
    user = _read(USERS_PATH).get(email)
    if not user or not hmac.compare_digest(user["hash"], _hash(password or "", user["salt"])):
        raise AuthError("Email or password is not right.")
    return _new_session(email)


def _new_session(email: str) -> dict:
    token = secrets.token_urlsafe(32)
    now = time.time()
    with _lock:
        sessions = {t: s for t, s in _read(SESSIONS_PATH).items() if s["exp"] > now}
        sessions[token] = {"email": email, "exp": now + SESSION_DAYS * 86400}
        _write(SESSIONS_PATH, sessions)
    return {"token": token, "name": _read(USERS_PATH)[email]["name"], "email": email}


def user_for(token: str | None) -> dict | None:
    if not token:
        return None
    session = _read(SESSIONS_PATH).get(token)
    if not session or session["exp"] < time.time():
        return None
    user = _read(USERS_PATH).get(session["email"])
    return {"email": session["email"], "name": user["name"]} if user else None


def sign_out(token: str | None) -> None:
    if not token:
        return
    with _lock:
        sessions = _read(SESSIONS_PATH)
        if sessions.pop(token, None):
            _write(SESSIONS_PATH, sessions)
