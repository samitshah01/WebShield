import hashlib
from django.contrib.auth.hashers import BasePasswordHasher


class UnsaltedMD5PasswordHasher(BasePasswordHasher):
    algorithm = "md5"

    def encode(self, password, salt=None):
        return f"md5${hashlib.md5(password.encode()).hexdigest()}"

    def verify(self, password, encoded):
        return self.encode(password) == encoded

    def safe_summary(self, encoded):
        return {"algorithm": self.algorithm, "hash": encoded.split("$", 1)[-1]}

    def must_update(self, encoded):
        return False

    def harden_runtime(self, password, encoded):
        pass
