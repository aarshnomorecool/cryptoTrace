from datetime import datetime
from typing import Literal

from pydantic import BaseModel, EmailStr, Field


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class RegisterRequest(BaseModel):
    name: str
    email: EmailStr
    password: str = Field(min_length=8)
    country: str
    role: Literal["admin", "exchange", "investigator"] = "exchange"
    exchange_id: str = "EXCHANGE-DEFAULT"


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: str
    name: str
    email: EmailStr
    country: str
    role: str
    exchange_id: str

    class Config:
        from_attributes = True


class KYCVerifyRequest(BaseModel):
    user_id: str
    id_number: str
    full_name: str
    country: str


class WalletAddRequest(BaseModel):
    user_id: str
    wallet_address: str
    blockchain: str = "ethereum"


class TransactionRecordRequest(BaseModel):
    tx_hash: str
    sender_wallet: str
    receiver_wallet: str
    amount: float = Field(gt=0)
    crypto_type: str
    timestamp: datetime | None = None
    exchange_id: str
    cross_border: bool = False


class TransactionResponse(BaseModel):
    tx_hash: str
    sender_wallet: str
    receiver_wallet: str
    amount: float
    crypto_type: str
    timestamp: datetime
    risk_score: int
    risk_level: str
    anomaly_score: float

    class Config:
        from_attributes = True


class BlacklistAddRequest(BaseModel):
    wallet_address: str
    reason: str


class IntelShareRequest(BaseModel):
    source_exchange_id: str
    target_wallet: str
    risk_note: str
    confidence: int = Field(ge=0, le=100)


class AlertResponse(BaseModel):
    tx_hash: str
    wallet_address: str
    risk_level: str
    message: str
    created_at: datetime

    class Config:
        from_attributes = True
