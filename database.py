from sqlalchemy import create_engine, Column, Integer, String, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
import datetime

Base = declarative_base()

class CarRegistration(Base):
    __tablename__ = 'registrations'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    plate_number = Column(String)
    owner_name = Column(String)
    vehicle_model = Column(String)
    year = Column(String)
    chassis_number = Column(String)
    engine_number = Column(String)
    status = Column(String, default="Pending")
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

engine = create_engine('sqlite:///car_registrations.db')
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)