import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI

def load_chat_model(fully_specified_name: str, temperature: float = 0.2):
    """Parse 'provider/model' and return a chat model instance"""
    provider, model = fully_specified_name.split("/",1)

    if provider == "google":
        return ChatGoogleGenerativeAI(model=model, temperature=temperature)
    if provider == "openrouter":
        return ChatOpenAI(
            model=model,
            temperature=temperature,
            base_url="https://openrouter.ai/api/v1",
            api_key=os.environ["OPENROUTER_API_KEY"],
        )
    raise ValueError(f"Unsupported Provider: {provider}")
