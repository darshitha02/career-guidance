
import os
import smtplib
import ssl
from email.message import EmailMessage

from fastapi import APIRouter, HTTPException, Header
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session
from dotenv import load_dotenv

from .database import SessionLocal
from .models import User
from .security import (
    hash_password,
    verify_password,
    create_access_token,
    verify_access_token
)
from .otp_utils import generate_otp

load_dotenv()

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


def send_email(to_email: str, subject: str, body: str) -> bool:
    smtp_host = os.getenv("SMTP_HOST")
    smtp_port = int(os.getenv("SMTP_PORT", "587"))
    smtp_user = os.getenv("SMTP_USER")
    smtp_password = os.getenv("SMTP_PASSWORD")
    smtp_from = os.getenv("SMTP_FROM") or smtp_user

    missing = [name for name, value in (
        ("SMTP_HOST", smtp_host),
        ("SMTP_USER", smtp_user),
        ("SMTP_PASSWORD", smtp_password),
    ) if not value]
    if missing:
        print(
            f"Email not sent because SMTP is not configured. Missing: {', '.join(missing)}"
        )
        return False

    message = EmailMessage()
    message["Subject"] = subject
    message["From"] = smtp_from
    message["To"] = to_email
    message.set_content(body)

    context = ssl.create_default_context()
    try:
        with smtplib.SMTP(smtp_host, smtp_port) as server:
            server.starttls(context=context)
            server.login(smtp_user, smtp_password)
            server.send_message(message)
    except Exception as exc:
        print(f"Failed to send email via SMTP: {exc}")
        return False

    return True


def send_otp_email(email: str, otp: str) -> bool:
    subject = "Your AI Career Guidance OTP"
    body = (
        f"Your one-time password (OTP) is: {otp}\n\n"
        "Use this OTP to reset your password. If you did not request this, please ignore this message."
    )
    return send_email(email, subject, body)


def get_current_user(authorization: str = Header(None)):

    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=401,
            detail="Invalid authentication credentials"
        )

    token = authorization.split(" ", 1)[1]

    try:
        email = verify_access_token(token)
    except Exception:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    db: Session = SessionLocal()
    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    return user



# ---------------- SCHEMAS ---------------- #

class SignupSchema(BaseModel):

    name: str
    email: EmailStr
    phone: str
    password: str


class LoginSchema(BaseModel):

    email: EmailStr
    password: str


class ForgotPasswordSchema(BaseModel):

    email: EmailStr


class VerifyOTPSchema(BaseModel):

    email: EmailStr
    otp: str


class ResetPasswordSchema(BaseModel):

    email: EmailStr
    new_password: str


# ---------------- SIGNUP ---------------- #

@router.post("/signup")
def signup(data: SignupSchema):

    db: Session = SessionLocal()

    existing = db.query(User).filter(
        User.email == data.email
    ).first()

    if existing:

        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    if not data.phone.isdigit() or len(data.phone) != 10:
        raise HTTPException(
            status_code=400,
            detail="Phone number must consist of exactly 10 digits"
        )

    user = User(
        name=data.name,
        email=data.email,
        phone=data.phone,
        password=hash_password(data.password)
    )

    db.add(user)

    db.commit()

    return {
        "message": "Signup successful"
    }


# ---------------- LOGIN ---------------- #

@router.post("/login")
def login(data: LoginSchema):

    db: Session = SessionLocal()

    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if not user:

        raise HTTPException(
            status_code=401,
            detail="Invalid email"
        )

    if not verify_password(
        data.password,
        user.password
    ):

        raise HTTPException(
            status_code=401,
            detail="Incorrect password"
        )

    token = create_access_token(
        {"sub": user.email}
    )

    return {
        "message": "Login successful",
        "access_token": token
    }


# ---------------- FORGOT PASSWORD ---------------- #

@router.post("/forgot-password")
def forgot_password(data: ForgotPasswordSchema):

    db: Session = SessionLocal()

    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if not user:

        raise HTTPException(
            status_code=404,
            detail="Email not found"
        )

    otp = generate_otp()

    user.otp = otp

    db.commit()

    email_sent = False
    try:
        email_sent = send_otp_email(user.email, otp)
    except Exception as exc:
        print(f"OTP email send failed: {exc}")

    print(f"OTP for {user.email}: {otp}")

    if email_sent:
        return {
            "message": "OTP sent successfully to your email address."
        }

    return {
        "message": "OTP generated successfully, but email delivery is not configured. Check server logs for the OTP.",
        "otp": otp
    }


# ---------------- VERIFY OTP ---------------- #

@router.post("/verify-otp")
def verify_otp(data: VerifyOTPSchema):

    db: Session = SessionLocal()

    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if not user:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if user.otp != data.otp:

        raise HTTPException(
            status_code=400,
            detail="Invalid OTP"
        )

    user.otp_verified = "true"

    db.commit()

    return {
        "message": "OTP verified"
    }


# ---------------- RESET PASSWORD ---------------- #

@router.post("/reset-password")
def reset_password(data: ResetPasswordSchema):

    db: Session = SessionLocal()

    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if not user:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if user.otp_verified != "true":

        raise HTTPException(
            status_code=401,
            detail="OTP not verified"
        )

    user.password = hash_password(
        data.new_password
    )

    user.otp_verified = "false"

    user.otp = None

    db.commit()

    return {
        "message": "Password reset successful"
    }

