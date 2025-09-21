from passlib.context import CryptContext

# Define the hashing algorithm (bcrypt is recommended)
token_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_token(token: str) -> str:
    """Hash a plain-text token."""
    return token_context.hash(token)

def verify_hashed_token(plain_token: str, hashed_token: str) -> bool:
    """Verify a plain-text token against its hash."""
    return token_context.verify(plain_token, hashed_token)
