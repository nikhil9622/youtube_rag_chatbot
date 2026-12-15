from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()


def get_chat_model():

    model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0.2)

    return model
