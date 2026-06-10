from datetime import datetime, timedelta
from typing import Optional

import bcrypt
from jose import JWTError, jwt

from config import settings


def hash_password(password: str) -> str:
    """
    Plain text পাসওয়ার্ডকে বাইটে রূপান্তর করে সল্ট (salt) সহ হ্যাশ করা।
    """
    # পাসওয়ার্ড স্ট্রিংকে বাইটে কনভার্ট করা
    password_bytes = password.encode('utf-8')
    
    # সল্ট জেনারেট করে হ্যাশ করা
    salt = bcrypt.gensalt()
    hashed_bytes = bcrypt.hashpw(password_bytes, salt)
    
    # ডাটাবেজে সেভ করার জন্য স্ট্রিংয়ে ডিকোড করা
    return hashed_bytes.decode('utf-8')


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    ইউজারের ইনপুট দেওয়া পাসওয়ার্ডের সাথে ডাটাবেজের হ্যাশ পাসওয়ার্ড মেলানো।
    """
    try:
        password_bytes = plain_password.encode('utf-8')
        hashed_bytes = hashed_password.encode('utf-8')
        return bcrypt.checkpw(password_bytes, hashed_bytes)
    except Exception:
        return False


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode["exp"] = expire
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def decode_token(token: str) -> Optional[dict]:
    try:
        return jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
    except JWTError:
        return None
