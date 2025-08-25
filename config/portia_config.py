import os
from portia.config import Config
from dotenv import load_dotenv

load_dotenv()

def get_portia_config():
    return Config(
        api_key=os.getenv("PORTIA_API_KEY"),
        model=os.getenv("PORTIA_MODEL", "gpt-4o-mini"),
        temperature=0.3,
        max_tokens=2000
    )