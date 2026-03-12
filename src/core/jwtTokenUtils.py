import jwt
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv
import os
from ..models import token
from pydantic import ValidationError
from ..models import User
from ..db.database import get_admin_db
from sqlalchemy.orm import Session
from fastapi import Depends,HTTPException

load_dotenv()

token_expiry = os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES")
secret_key = os.getenv("SECRET_KEY")
algorithm = os.getenv("ALGORITHM")

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=int(token_expiry))
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, secret_key, algorithm=algorithm)
    return encoded_jwt


def verify_token(token: str, credentials_exception,db):
    try:
        payload = jwt.decode(token, secret_key, algorithms=[algorithm])

        username = payload.get("sub")
        if username is None:
            raise credentials_exception
        
        user = db.query(User).filter(User.email == username).first()

        if not user:
            raise HTTPException(status_code=401)
        
        print(user)

        return user

    except (jwt.InvalidTokenError, ValidationError):
        raise credentials_exception






