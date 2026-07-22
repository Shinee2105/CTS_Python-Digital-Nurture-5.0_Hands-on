from passlib.context import CryptContext

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(
    plain_password: str,
    hashed_password: str
) -> bool:
    return pwd_context.verify(
        plain_password,
        hashed_password
    )

# bcrypt is preferred over MD5/SHA-256 because it is intentionally slow
# and includes a work factor (cost). This makes brute-force attacks
# significantly more difficult. MD5 and SHA-256 are designed for speed
# and are not suitable for password storage.