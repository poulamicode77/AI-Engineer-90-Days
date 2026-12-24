from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
load_dotenv()

prompt = PromptTemplate.from_template(
    "Suggest six {object} names"
)
final_prompt = prompt.invoke({
    "object" : "Cat"
})
print(final_prompt)