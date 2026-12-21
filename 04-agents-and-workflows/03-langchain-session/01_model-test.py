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

#Send a question to the model
response = model.invoke("Explain Langchain in simple words")

#Show generated response
print(response)
print(response.content)