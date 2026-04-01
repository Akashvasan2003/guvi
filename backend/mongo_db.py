# mongo_db.py — in-memory profile store (until MongoDB is installed)

_profiles = {}

class _Collection:
    def find_one(self, query, projection=None):
        return _profiles.get(query.get("email"))

    def update_one(self, query, update, upsert=False):
        email = query.get("email")
        if email:
            existing = _profiles.get(email, {})
            existing.update(update.get("$set", {}))
            _profiles[email] = existing

profiles = _Collection()
