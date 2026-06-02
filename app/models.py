from sqlalchemy import Column, Integer, String, Text
from .database import Base



class CareerReport(Base):
    __tablename__ = "career_reports"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100))
    career = Column(String(100))
    score = Column(String(20))


class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(128))
    email = Column(String(128))
    academic = Column(String(256))
    skills = Column(Text)
    interests = Column(Text)
    personality = Column(String(128))
class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100))

    email = Column(String(100), unique=True)

    phone = Column(String(20), nullable=True)

    password = Column(String(255))

    otp = Column(String(10), nullable=True)

    otp_verified = Column(String(10), default="false")