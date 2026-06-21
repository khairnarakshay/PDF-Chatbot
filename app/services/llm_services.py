from langchain_google_genai import ChatGoogleGenerativeAI
from app.core.config import GOOGLE_API_KEY

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=GOOGLE_API_KEY,
    temperature=0
)

embedding_model = ChatGoogleGenerativeAI(
    model="gemini-embedding-2",
    google_api_key=GOOGLE_API_KEY,
    temperature=0
)