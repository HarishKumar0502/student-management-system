from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
db_url="postgresql://postgres:0000@localhost:5432/college"
engine=create_engine(db_url)
session=sessionmaker(autoflush=False,autocommit=False , bind=engine)