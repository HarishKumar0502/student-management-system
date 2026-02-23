from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column , Integer,String
Base=declarative_base()
class students(Base):
    __tablename__="student"
    id= Column(Integer ,primary_key=True,index=True,autoincrement=True) 
    name= Column(String)
    parent= Column(String)
    parent_no= Column(String)