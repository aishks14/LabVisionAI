"""
=========================================================
LabVisionAI
Password Manager

Author  : Aishwarya Kumar Singh
Version : 1.0.0

Password hashing and verification.
=========================================================
"""

from __future__ import annotations

import secrets
from hashlib import pbkdf2_hmac


class PasswordManager:
    """Password hashing using PBKDF2."""

    ALGORITHM = "sha256"
    ITERATIONS = 600_000
    SALT_SIZE = 16

    @classmethod
    def hash_password(cls, password: str) -> str:
        """
        Hash a password.

        Returns:
            salt:hash
        """

        salt = secrets.token_bytes(cls.SALT_SIZE)

        password_hash = pbkdf2_hmac(
            cls.ALGORITHM,
            password.encode("utf-8"),
            salt,
            cls.ITERATIONS,
        )

        return (
            f"{salt.hex()}:"
            f"{password_hash.hex()}"
        )

    @classmethod
    def verify_password(
        cls,
        password: str,
        stored_hash: str,
    ) -> bool:
        """
        Verify a password.
        """

        try:
            salt_hex, hash_hex = stored_hash.split(":")
        except ValueError:
            return False

        salt = bytes.fromhex(salt_hex)

        password_hash = pbkdf2_hmac(
            cls.ALGORITHM,
            password.encode("utf-8"),
            salt,
            cls.ITERATIONS,
        )

        return secrets.compare_digest(
            password_hash.hex(),
            hash_hex,
        )


password_manager = PasswordManager()