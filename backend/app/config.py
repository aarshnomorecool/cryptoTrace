from functools import lru_cache
from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "CryptoTrace API"
    api_prefix: str = "/api/v1"
    secret_key: str = Field(default="change-me-in-production", min_length=16)
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 120
    database_url: str = "sqlite:///./cryptotrace.db"
    cors_origins: str = "http://localhost:5173"
    blockchain_rpc_url: str = "https://rpc.sepolia.org"
    blockchain_chain_id: int = 11155111
    encryption_key: str = "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA="
    neo4j_uri: str = ""
    neo4j_user: str = ""
    neo4j_password: str = ""

    class Config:
        env_file = ".env"
        extra = "ignore"


@lru_cache
def get_settings() -> Settings:
    return Settings()
