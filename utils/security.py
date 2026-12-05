import secrets
from flask import session

def generate_csrf_token():
    """Generates a random token and stores it in the user's session."""
    if '_csrf_token' not in session:
        session['_csrf_token'] = secrets.token_hex(16)
    return session['_csrf_token']