# redis_client.py — in-memory session store (fallback when Redis is unavailable)
# Replace with real Redis once installed

_store = {}  # token → email

def set_token(token: str, email: str):
    _store[token] = email

def get_email(token: str):
    return _store.get(token)

def delete_token(token: str):
    _store.pop(token, None)
