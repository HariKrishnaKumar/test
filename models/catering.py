from sqlalchemy import Column, Integer, String, DateTime, Text
from database.database import Base

class CateringRequest(Base):
    __tablename__ = "catering_requests"

    id = Column(Integer, primary_key=True, index=True)
    client_name = Column(String, nullable=False)
    event_type = Column(String, nullable=False)
    event_date = Column(DateTime, nullable=False)
    number_of_attendees = Column(Integer, nullable=False)
    menu_preferences = Column(Text, nullable=True)
    venue_address = Column(String, nullable=False)
    contact_email = Column(String, nullable=False)
    status = Column(String, default="Pending", nullable=False)