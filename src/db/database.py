from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
import os
from dotenv import load_dotenv
from urllib.parse import quote_plus

load_dotenv()


db_host = os.getenv("DB_HOST")
db_name = os.getenv("DB_NAME")


db_admin =os.getenv("DB_ADMIN")
db_admin_pass = quote_plus(os.getenv("DB_ADMIN_PASSWORD"))


db_user = os.getenv("DB_USER")
db_user_password = quote_plus(os.getenv("DB_USER_PASSWORD"))


#---------------------Database URl Setup Start---------------------------------------#

admin_Database_Url = (f"postgresql+psycopg://{db_admin}:{db_admin_pass}"
                      f"@{db_host}:5432/{db_name}")


user_Database_Url = (f"postgresql+psycopg://{db_user}:{db_user_password}"
                     f"@{db_host}:5432/{db_name}")

#---------------------Database URl Setup End-----------------------------------------#


admin_engine = create_engine(admin_Database_Url,echo=True)
user_engine = create_engine(user_Database_Url,echo=True)


admin_Session = sessionmaker(bind=admin_engine,autoflush=False,autocommit=False)
user_Session = sessionmaker(bind=user_engine,autoflush=False,autocommit=False)

Base = declarative_base()

def get_user_db():
    db = user_Session()
    try:
        yield  db
    finally:
        db.close()


def get_admin_db():
    db = admin_Session()
    try:
        yield db
    finally:
        db.close()