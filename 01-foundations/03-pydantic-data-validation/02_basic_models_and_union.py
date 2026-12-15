from datetime import datetime
from pydantic import BaseModel, ValidationError

class User(BaseModel):
    uid: int
    username: str
    email: str

    verified_at: datetime | None = None #Union is being used here
    bio: str = "" #I have declaring default value here
    is_active: bool = True #Agin this is default value

    full_name: str | None = None #Union is being used here

# user = User(
#     uid = 123,
#     username="Poulami",
#     email="poulami120@gmail.com"
# ) 

# user.bio = "Gen AI Developer" #Re assigning
# print(user)
# print(user.username) # When want a particular field

try:
    user = User(
        uid = 123,
        username=None,
        email=123
) 
except ValidationError as e:
    print(e)

user.bio = "Gen AI Developer"

print(user.model_dump_json(indent=2)) #printing user details in json format with indentation