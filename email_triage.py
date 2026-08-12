import os
from openai import OpenAI
from dotenv import load_dotenv
from pydantic import BaseModel
from enum import Enum

class Priority(str,Enum):
    HIGH="High"
    MEDIUM="Medium"
    LOW="Low"

class EmailTriage(BaseModel):
    category:str
    sentiment:str
    priority:Priority
    requires_response:bool
    
load_dotenv() 
api_key = os.getenv("OPENAI_API_KEY")  

if not api_key:
     raise ValueError("OPENAI_API_KEY is not set in the environment variables.")
 
    
def triage_email(client, email):
    response = client.responses.parse(
        model="gpt-5-mini",
        input=[
            {
                "role": "system",
                "content": (
                    "Classify the customer email. "
                    "Determine its category, sentiment, priority, "
                    "and whether it requires a response."
                ),
            },
            {
                "role": "user",
                "content": email,
            },
        ],
        text_format=EmailTriage,
    )

    return response.output_parsed

def handle_triage(result):
    print(result)

    if result.priority == Priority.HIGH:
        print("🚨 HIGH PRIORITY: Escalate to support manager.")

    elif result.priority == Priority.MEDIUM:
        print("📋 NORMAL PRIORITY: Add to support queue.")

    else:
        print("🤖 LOW PRIORITY: Can be handled automatically.")

    if result.requires_response:
        print("📧 A response is required.")    
    
 

client = OpenAI(api_key=api_key)  

user_input = input("\nYou: ")

result = triage_email(client, user_input)

handle_triage(result)