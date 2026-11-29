from dataclasses import dataclass
from pathlib import Path
from typing import Annotated, Literal

from dotenv import find_dotenv
from pydantic import BaseModel, Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

__all__ = ("settings", )


class AppSettings(BaseModel):
    title: str = "FastAPI Course Lesson 24"

    mode: Literal["PROD", "DEV"]


class DocsSettings(BaseModel):
    username: SecretStr
    password: SecretStr


class ApiSettings(BaseModel):
    version: str = "v1"

    @property
    def prefix(self) -> str:
        return f"/api/{self.version}"


class CookieTokenSettings(BaseModel):
    key: str = "refresh_token"
    httponly: bool = True
    samesite: str = "strict"


class TokenSettings(BaseModel):
    secret: SecretStr
    algorithm: str
    access_ttl: Annotated[int, Field(ge=0, description="minutes")]
    refresh_ttl: Annotated[int, Field(ge=0, description="days")]

    cookie: CookieTokenSettings = CookieTokenSettings()


@dataclass(frozen=True)
class RoleRateLimit:
    guest: str = "5/minute"
    user: str = "20/minute"
    admin: str = "1000/minute"


@dataclass(frozen=True)
class EndpointRateLimit:
    register: str = "1/minute"
    login: str = "5/minute"

    roles: RoleRateLimit = RoleRateLimit()


class RateLimitSettings(BaseModel):
    endpoints: EndpointRateLimit = EndpointRateLimit()


class HashSettings(BaseModel):
    algorithms: list[str] = ["argon2"]


class PermissionsSettings(BaseModel):
    file: str = "permissions.json"

    @property
    def path(self) -> Path:
        return Path(__file__).parent / self.file


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=find_dotenv(),
        env_file_encoding="utf-8",
        env_prefix="app_",
        env_nested_delimiter="__",
        extra="ignore",
    )

    token: TokenSettings
    app: AppSettings
    docs: DocsSettings
    rate_limit: RateLimitSettings = RateLimitSettings()
    api: ApiSettings = ApiSettings()
    hash: HashSettings = HashSettings()
    permission: PermissionsSettings = PermissionsSettings()



settings = Settings()
