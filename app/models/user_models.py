from datetime import date, datetime
from typing import List, Optional
import uuid
from sqlalchemy import Date, DateTime, ForeignKey, Integer, Numeric, String, UUID, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    is_active: Mapped[bool] = mapped_column(default=True, nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    mobile: Mapped[Optional[str]] = mapped_column(
        String(15), unique=True, nullable=True
    )
    otp_code: Mapped[Optional[str]] = mapped_column(
        String(10), nullable=True
    )
    otp_expires_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    public_key: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    user_detail: Mapped[Optional["UserDetail"]] = relationship(
        back_populates="user", uselist=False, cascade="all, delete-orphan"
    )
    account_permissions: Mapped[List["UserAccountPermission"]] = relationship(
        back_populates="user", cascade="all, delete-orphan"
    )


class UserDetail(Base):
    __tablename__ = "user_details"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False
    )
    email: Mapped[str] = mapped_column(
        String(100), unique=True, nullable=False
    )
    dob: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    occupation: Mapped[Optional[str]] = mapped_column(
        String(100), nullable=True
    )

    user: Mapped["User"] = relationship(back_populates="user_detail")


class Account(Base):
    __tablename__ = "accounts"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    broker_name: Mapped[str] = mapped_column(String(100), nullable=False)
    account_number: Mapped[str] = mapped_column(
        String(100), unique=True, nullable=False
    )
    api_key_encrypted: Mapped[Optional[str]] = mapped_column(String(512), nullable=True)
    api_secret_encrypted: Mapped[Optional[str]] = mapped_column(String(512), nullable=True)
    access_token_encrypted: Mapped[Optional[str]] = mapped_column(String(1024), nullable=True)
    token_expires_at: Mapped[Optional[datetime]] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    user_permissions: Mapped[List["UserAccountPermission"]] = relationship(
        back_populates="account", cascade="all, delete-orphan"
    )
    shares: Mapped[List["Share"]] = relationship(
        back_populates="account", cascade="all, delete-orphan"
    )
    holdings: Mapped[List["Holding"]] = relationship(
        back_populates="account", cascade="all, delete-orphan"
    )
    mutual_funds: Mapped[List["MutualFund"]] = relationship(
        back_populates="account", cascade="all, delete-orphan"
    )


class UserAccountPermission(Base):
    __tablename__ = "user_account_permissions"

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), primary_key=True
    )
    account_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("accounts.id", ondelete="CASCADE"), primary_key=True
    )
    permission_level: Mapped[str] = mapped_column(String(50), default="OWNER", nullable=False)
    granted_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    user: Mapped["User"] = relationship(back_populates="account_permissions")
    account: Mapped["Account"] = relationship(back_populates="user_permissions")


class Share(Base):
    __tablename__ = "shares"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    account_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("accounts.id", ondelete="CASCADE"), nullable=False, index=True
    )
    ticker: Mapped[str] = mapped_column(String(20), nullable=False, index=True)
    company_name: Mapped[str] = mapped_column(String(255), nullable=False)
    quantity: Mapped[float] = mapped_column(Numeric(18, 4), nullable=False)
    average_buy_price: Mapped[float] = mapped_column(Numeric(18, 4), nullable=False)

    account: Mapped["Account"] = relationship(back_populates="shares")


class Holding(Base):
    __tablename__ = "holdings"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    account_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("accounts.id", ondelete="CASCADE"), nullable=False, index=True
    )
    asset_class: Mapped[str] = mapped_column(String(50), nullable=False)
    total_value: Mapped[float] = mapped_column(Numeric(18, 4), nullable=False)
    currency: Mapped[str] = mapped_column(String(3), default="USD", nullable=False)

    account: Mapped["Account"] = relationship(back_populates="holdings")


class MutualFund(Base):
    __tablename__ = "mutual_funds"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    account_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("accounts.id", ondelete="CASCADE"), nullable=False, index=True
    )
    scheme_code: Mapped[str] = mapped_column(String(50), nullable=False, index=True)
    scheme_name: Mapped[str] = mapped_column(String(255), nullable=False)
    units: Mapped[float] = mapped_column(Numeric(18, 4), nullable=False)
    nav: Mapped[float] = mapped_column(Numeric(18, 4), nullable=False)

    account: Mapped["Account"] = relationship(back_populates="mutual_funds")
