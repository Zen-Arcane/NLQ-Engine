from ..db.database import Base 
from sqlalchemy.orm import Mapped,mapped_column,relationship
from sqlalchemy import String,Integer,ForeignKey

class Customer(Base):

    __tablename__ = "customer"

    customer_id:Mapped[int] = mapped_column(Integer,primary_key=True)
    customer_name:Mapped[str] = mapped_column(String,nullable=False)

    segment: Mapped[str] = mapped_column(String)
    region_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("region.region_id"),
        nullable=False
    )
    region = relationship("Region",back_populates="customers")



