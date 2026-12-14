# #python code without pydanctic
# def create_user(username, email, age):
#     if not isinstance(username, str):
#         raise TypeError("Username must be a string")
#     if not isinstance(email, str):
#         raise TypeError("Invalid email format")
#     if not isinstance(age, int):
#         raise TypeError("Age must be an interger")

#     return {"username": username, "email": email, "age": age}

# user1 = create_user("Poulami", "abc@gmail.com", 26)
# print(user1)
# user2 = create_user("Donn", None, "two")
# print(user2)

#Pydantic is a Data Validation Library of Python
#BaseModel

from pydantic import BaseModel

class User(BaseModel):
    username: str
    email: str
    age: int

user1 = User(username="Poulami", email="abc@gmail.com", age=26)
print(user1)
user2 = User(username="Donn", email=None, age="two")
print(user2)
