import os
from dotenv import load_dotenv

# Load variables from the .env file
load_dotenv()

# Read the variables
api_key = os.getenv("API_KEY")
database_url = os.getenv("DATABASE_URL")

# Print them
print("API_KEY:", api_key)
print("DATABASE_URL:", database_url)

