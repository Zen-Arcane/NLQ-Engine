from fastapi import Depends,APIRouter,HTTPException,Request
from ..middleware.authInterceptor import get_current_user
from ..services import chatService
from ..db.database import get_admin_db
from ..models.conversations import Conversation
from ..models.user import User
from ..schemas.conversations import ConversationResponse
from uuid import UUID
from sqlalchemy.orm import Session

router = APIRouter(
    prefix="/chats",
    tags=["chats"]
)


@router.post('/conversation/create', response_model=ConversationResponse)
def create_conversations(current_user : User = Depends(get_current_user),db : Session = Depends(get_admin_db)):
    return chatService.create_conversation(current_user.id,db)


@router.get('/conversation/{id}')
def get_conversations( id: UUID,current_user : User = Depends(get_current_user),db : Session = Depends(get_admin_db)):
    
    print(current_user)

    return chatService.get_conversation(db,id)

@router.get('/conversations')
def get_user_conversations(current_user : User = Depends(get_current_user),db : Session = Depends(get_admin_db)):
    return chatService.get_user_conversations(current_user.id,db)
    