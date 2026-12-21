from langchain_google_genai import ChatGoogleGenerativeAI

model = ChatGoogleGenerativeAI(
    model = "gemini-3.5-Flash",
    temperature = 0.6
)

response = model.invoke()

print(response)
print(response.content)