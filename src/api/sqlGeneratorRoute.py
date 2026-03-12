from fastapi import APIRouter,Depends
from ..schemas import user
from sqlalchemy.orm import Session
from ..db.database import get_user_db,get_admin_db
from ..services import sqlGeneratorService
from ..middleware.authInterceptor import get_current_user
from ..models.user import User


router = APIRouter(

    prefix='/generator',
    tags=['generator']
)


@router.post("/submitQuery")
def submit_query(request:user.UserQuery,db: Session = Depends(get_admin_db),current_user : User = Depends(get_current_user),db_user :Session = Depends(get_user_db) ):
    print(current_user) 
    conversation_id = request.conversation_id
    user_input = request.query
    return sqlGeneratorService.handle_message(db,conversation_id,user_input,db_user)