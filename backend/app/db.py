import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

load_dotenv()

DATABASE_URL = os.getenv('NEON_DB_URL')

engine = create_engine(DATABASE_URL, echo= True, future= True)

Sessionlocal = sessionmaker(autocommit = False, autoflush= False, bind=engine)

Base = declarative_base()
