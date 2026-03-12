from ..db.database import Base 
from sqlalchemy.orm import Mapped,mapped_column,relationship
from sqlalchemy import String,ForeignKey,Integer


class SalesRep(Base):


    __tablename__ = "sales_rep"

    sales_rep_id:Mapped[int] = mapped_column(Integer,primary_key=True)
    rep_name:Mapped[str] = mapped_column(String,nullable=False)
    region_id:Mapped[int]= mapped_column(Integer,ForeignKey("region.region_id"),nullable=False)

    region = relationship("Region",back_populates="sales_reps")


    