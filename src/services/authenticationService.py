
from sqlalchemy import or_
from ..models.user import User
from fastapi import HTTPException,status
from ..core.hashing import Hash
from ..core import jwtTokenUtils


def user_login(response,request,db):
    user = db.query(User).filter(
         or_(
            User.username == request.username,
            User.email == request.username
        )
    ).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f"User with the username : "
                            f"{request.username} does  not Exist !")
    
    print(request.password)
    print(user.password)
    print(Hash.get_password_hash(request.password))
    
    if not Hash.verify_password(request.password,user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Incorrect Password !")
    
    token = jwtTokenUtils.create_access_token(data={"sub": user.email})
    response.set_cookie(
        key="auth_token",
        value=token,
        httponly=True,
        secure=False,
        samesite="lax",
        max_age=1800,
        path="/"
    )
    response.status_code = status.HTTP_200_OK
    response.data = {"username":user.username,"email":user.email}
    return {"message":"Logged In","response":response}
    