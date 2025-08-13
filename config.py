import os
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

# Now read them as environment variables
API_KEY = os.getenv("API_KEY")
ENDPOINT = os.getenv("ENDPOINT")
MODEL = os.getenv("MODEL")

# Optional: Raise an error if API_KEY is missing
if not API_KEY:
    raise ValueError(" API_KEY not found. Please set it in your .env file.")
