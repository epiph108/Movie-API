from pydantic import BaseModel, ConfigDict, EmailStr, Field

class UserRegister(BaseModel):
    email: EmailStr = Field(examples=["ravi@example.com"])
    password: str = Field(min_length=8, max_length=128, examples=["secret123"])
  
class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)

class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    role: str

class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"