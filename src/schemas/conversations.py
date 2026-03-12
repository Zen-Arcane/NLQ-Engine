from pydantic import BaseModel
from datetime import datetime
from uuid import UUID   

class ConversationResponse(BaseModel):
    id: UUID
    title: str
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True  