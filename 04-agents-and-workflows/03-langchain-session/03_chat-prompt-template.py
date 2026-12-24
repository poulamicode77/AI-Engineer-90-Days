from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
load_dotenv()

chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a {profession}"),
    ("human","Explain me {topic}") 
])

messages = chat_prompt.invoke({
    "profession" : "doctor",
    "topic": "cavity"
})
print(messages)