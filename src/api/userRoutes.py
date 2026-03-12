from fastapi import APIRouter,HTTPException,Depends
from sqlalchemy.orm import Session
from ..services import userService
from ..schemas import user,region
from ..db.database import get_user_db,get_admin_db



router = APIRouter(

    prefix="/user",
    tags=["user"]
)


@router.get("/")
def home():
    return userService.home()



@router.post("/register")
def register(request:user.UserRegister,db: Session = Depends(get_admin_db)):
    return userService.register_user(request,db)


@router.post("test-route")
def fetch_test(request:region.Region,db:Session = Depends(get_user_db)):
    return userService.fetch_region(request,db)





