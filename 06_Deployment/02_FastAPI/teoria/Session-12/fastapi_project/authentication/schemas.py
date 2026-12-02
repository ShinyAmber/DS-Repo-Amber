from pydantic import BaseModel, EmailStr


class UserBase(BaseModel):
    email: EmailStr

    class Config:
        from_attributes = True


class UserCreate(UserBase):
    password: str


class User(UserBase):
    id: int
    hashed_password: str  # we store the password BUT hashed


class UserRead(UserBase):
    id: int  # good practice not to leak hashed passwords
