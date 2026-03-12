from ..models.conversations import Conversation
from ..models.message import Message


def cleanup_empty_conversations(db, user_id):

    query = (
        db.query(Conversation)
        .filter(Conversation.user_id == user_id)
        .filter(~Conversation.messages.any())
    )

    empty_chats = query.all()

    for chat in empty_chats:
        db.delete(chat)


def create_conversation(user_id,db):

    cleanup_empty_conversations(db, user_id)

    conversation = Conversation(
        user_id=user_id,
        title="New Chat"
    )

    db.add(conversation)

    db.flush()
    db.refresh(conversation)

    db.commit()

    print("conv",conversation)

    return conversation


def get_conversation(db, id):
   messages = (
        db.query(Message)
        .filter(Message.conversation_id == id)
        .order_by(Message.created_at.asc())
        .all()
    )
   return messages


def get_user_conversations(user_id,db):

    return (
        db.query(Conversation)
        .filter(Conversation.user_id == user_id)
        .order_by(Conversation.created_at.desc())
        .all()
    )