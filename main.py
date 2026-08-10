import os 
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # Load environment variables from .env file
api_key = os.getenv("OPENAI_API_KEY")  # Get the API key from environment variables

if not api_key:
     raise ValueError("OPENAI_API_KEY is not set in the environment variables.")
 
client = OpenAI(api_key=api_key)  # Initialize the OpenAI client with the API key


print("AI Automation Assistant")
print("Type 'exit' or 'quit' to leave.")

while True:
    user_input = input("\nYou: ")
    if user_input.lower() in ["exit", "quit"]:
        print("AI: Goodbye!")
        break
    try:
        response = client.responses.create(
            model="gpt-5-mini",
            input =user_input   
        )
        
        print(f"\nAI: {response.output_text}")   
    except Exception as e:
        print(f"\nError:{e}")
        
