from sqlalchemy import Column, Integer, String, DateTime
from database.database import Base

class Reservation(Base):
    __tablename__ = "reservations"

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String, nullable=False)
    date_time = Column(DateTime, nullable=False)
    number_of_guests = Column(Integer, nullable=False)
    contact_info = Column(String, nullable=False)
    table_number = Column(Integer, nullable=True)