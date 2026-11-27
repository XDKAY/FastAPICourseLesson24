from pydantic import BaseModel


class TokenResponseScheme(BaseModel):
    access_token: str
    token_type: str = "Bearer"
