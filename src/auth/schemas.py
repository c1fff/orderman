from pydantic import BaseModel, Field


    #1: "admin",
    #2: "oberkellner",
    #3: "kellner"

class KellnerBase(BaseModel):
    name: str
    role: str

class KellnerCreate(KellnerBase):
    pin: str = Field(max_length=4)

class KellnerLogin(BaseModel):
    pin: str

class KellnerDelete(KellnerLogin):
    id: int


