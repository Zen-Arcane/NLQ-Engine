from fastapi import APIRouter,Depends,Response
from ..models.user import User
from fastapi.security import  OAuth2PasswordRequestForm
from ..services import authenticationService
from ..db.database import get_admin_db
from sqlalchemy.orm import Session  
from ..schemas.user import UserRequest
from ..middleware.authInterceptor import get_current_user

router = APIRouter(

    prefix='/auth',
    tags=['auth']
)

@router.get("/me")
def get_me(current_user : User = Depends(get_current_user)):
    return {"user": current_user}


@router.get("/test")
def test():
    return {"ok": True}

@router.post("/login")
def user_login(response:Response,request:UserRequest,db: Session = Depends(get_admin_db)):
    return authenticationService.user_login(response,request,db)

@router.post("/logout")
def logout(response: Response):
    response.delete_cookie("auth_token")
    return {"message": "Logged out"}
     