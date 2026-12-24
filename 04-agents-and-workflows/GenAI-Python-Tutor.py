from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
load_dotenv()
from langchain_core.messages import(
    SystemMessage,
    HumanMessage
)

#Intialize model 
model = ChatGoogleGenerativeAI(
    model = "gemini-helium",
    temperature = 0.5
)

messages = [
    SystemMessage(
        content="You are a beginner friendly Python Tutor"
    ),
    HumanMessage(
        content="What is Python variable?"
    )
]
response1 = model.invoke(messages)
print(response1)

messages.append(response1)
messages.append(
    HumanMessage(
        content= "Can you give me an example?" #Human message is a class so need an instance for it
    ) 
    )

response2 = model.invoke(messages)
print(response2.content)

