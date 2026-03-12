from ..db.database import Base 
from sqlalchemy import Column,String,Integer
from sqlalchemy.orm import Mapped,mapped_column,relationship


class Region(Base):
    
    __tablename__ = "region"


    region_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    region_name: Mapped[str] = mapped_column(String,nullable=False)
    zone: Mapped[str] = mapped_column(String,nullable=False)

    sales_reps = relationship("SalesRep", back_populates="region")
    customers = relationship("Customer",back_populates="region")
