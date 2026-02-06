from pydantic import BaseModel, HttpUrl

class URLCreate(BaseModel):
    target_url: HttpUrl

class URLUpdate(BaseModel):
    target_url: HttpUrl | None = None
    is_active: bool | None = None

class URLInfo(BaseModel):
    target_url: HttpUrl
    short_code: str
    is_active: bool = True