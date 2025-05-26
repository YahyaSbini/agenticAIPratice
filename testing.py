from typing import Dict
from pydantic import BaseModel,Field

class User(BaseModel):
    name: str
    age: int


user1 = User(name='yahya',age=26)
print(user1)
print(user1.dict())
#rdfgsaedr