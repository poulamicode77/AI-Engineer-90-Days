from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import (
    SystemMessage,
    HumanMessage
)
#Initialize a Gemini Model
model = ChatGoogleGenerativeAI(
    model = "gemini-3.5-Flash",
    temperature = 0.6
)

#Conversation History
messages =[
    SystemMessage(
        content= "You are an bestfriend and mentor"
    ),
    HumanMessage(
        content= "Shall I spend all my money?"
    )
]
#Send a question to the model
response1 = model.invoke("Explain Langchain in simple words")

#Show generated response
print("Hey", response1.content)

messages.append(response1)

messages.append(
    HumanMessage (
        content= "How to do savings?"
    ) 
)

response2 = model.invoke(messages)
print(response2.content)