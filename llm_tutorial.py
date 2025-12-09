from langchain.chat_models import ChatOpenAI
from langchain.prompts import ChatPromptTemplate, SystemMessagePromptTemplate, HumanMessagePromptTemplate
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize LangChain LLM
llm = ChatOpenAI(
    model_name="gpt-4",
    temperature=0,
    openai_api_key=os.getenv("OPENAI_API_KEY")
)

# Load the prompt template
system_prompt = open("prompt_template.txt").read()

def generate_query(question):
    # Create LangChain prompt messages
    prompt = ChatPromptTemplate.from_messages([
        SystemMessagePromptTemplate.from_template(system_prompt),
        HumanMessagePromptTemplate.from_template("Question:\n{question}")
    ])

    # Format the prompt with the question
    formatted_prompt = prompt.format_prompt(question=question).to_messages()

    # Call the LLM
    response = llm(formatted_prompt)

    query = response.content.strip()
    if query.startswith("Query:"):
        query = query.replace("Query:", "", 1).strip()
    query = query.replace("\n", " ").strip()
    
    return query
