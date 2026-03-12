from ..core.jwtTokenUtils import verify_token
from fastapi import HTTPException,status,Depends,Request
from fastapi.security import  OAuth2PasswordBearer
from ..db.database import get_admin_db
from sqlalchemy.orm import Session  

#oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

authenticate_value = "Bearer"
credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": authenticate_value},
    )

def get_current_user(request: Request,db:Session = Depends(get_admin_db)):
    token = request.cookies.get("auth_token")
    if not token:
        raise credentials_exception
    return verify_token(token,credentials_exception,db)