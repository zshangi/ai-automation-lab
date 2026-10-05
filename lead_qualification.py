import os
from enum import Enum

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel

import smtplib
from email.message import EmailMessage

def send_sales_email(result):
    message = EmailMessage()

    message["Subject"] = "🔥 New Lead Requires Sales Contact"
    message["From"] = os.getenv("SMTP_USER")
    message["To"] = os.getenv("SALES_EMAIL")

    message.set_content(
        f"""
New lead requires sales contact.

Company: {result.company}
Budget: {result.budget}
Employees: {result.number_of_employee}
Timeline: {result.timeline}
Need: {result.need}

Please follow up with this lead.
"""
    )

    with smtplib.SMTP(
        os.getenv("SMTP_HOST"),
        int(os.getenv("SMTP_PORT"))
    ) as server:
        server.starttls()
        server.login(
            os.getenv("SMTP_USER"),
            os.getenv("SMTP_PASSWORD")
        )
        server.send_message(message)
        
        
class LeadQuality(str, Enum):
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


class Timeline(str, Enum):
    ASAP = "as soon as possible"
    ONE_WEEK = "within a week"
    THIS_MONTH = "this month"
    NEXT_MONTH = "next month"
    ONE_YEAR = "within a year"


class LeadQualification(BaseModel):
    company: str | None = None
    budget: float | None = None
    timeline: Timeline | None = None
    number_of_employee: int | None = None
    lead_quality: LeadQuality
    need: str
    requires_sales_contact: bool

class LeadAction(str, Enum):
    CONTACT_SALES = "Contact Sales"
    REQUEST_INFORMATION = "Request Information"
    ADD_TO_QUEUE = "Add to Queue"
    AUTOMATE = "Automate"

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError(
        "OPENAI_API_KEY is not set in the environment variables."
    )


def qualify_lead(client, lead):
    response = client.responses.parse(
        model="gpt-5-mini",
        input=[
            {
                "role": "system",
                "content": (
                    "Qualify the lead. "
                    "Extract all relevant business information from the lead "
                    "and assess it for sales follow-up. "
                    "Do not guess or invent missing information. "
                    "If a field is not explicitly available in the lead, "
                    "return None."
                ),
            },
            {
                "role": "user",
                "content": lead,
            },
        ],
        text_format=LeadQualification,
    )

    return response.output_parsed


def determine_lead_quality(result):
    """
    Determine final lead quality using deterministic business rules.
    """

    if (
        result.budget is None
        or result.number_of_employee is None
        or result.timeline is None
    ):
        return None

    if (
        result.budget > 5000
        and result.number_of_employee > 50
        and result.timeline == Timeline.ASAP
    ):
        return LeadQuality.HIGH

    if (
        3000 < result.budget <= 5000
        and result.number_of_employee > 50
        and result.timeline in {
            Timeline.ASAP,
            Timeline.NEXT_MONTH,
        }
    ):
        return LeadQuality.MEDIUM

    return LeadQuality.LOW

def determine_action(result, final_quality):
    if result.requires_sales_contact:
        return LeadAction.CONTACT_SALES

    if final_quality is None:
        return LeadAction.REQUEST_INFORMATION

    if final_quality == LeadQuality.HIGH:
        return LeadAction.CONTACT_SALES

    if final_quality == LeadQuality.MEDIUM:
        return LeadAction.ADD_TO_QUEUE

    return LeadAction.AUTOMATE
        
def execute_action(action, result):
    if action == LeadAction.CONTACT_SALES:
        send_sales_email(result)
        print("📞 Sales notification sent successfully")

    elif action == LeadAction.REQUEST_INFORMATION:
        print("📧 Requesting missing information")

    elif action == LeadAction.ADD_TO_QUEUE:
        print("📋 Adding lead to sales queue")

    elif action == LeadAction.AUTOMATE:
        print("🤖 Handling lead automatically")       
    
    
def handle_qualify(result):
    print("\n--- Lead Analysis ---")
    print(result)

    final_quality = determine_lead_quality(result)

    if final_quality is not None:
        print(f"\nFinal Lead Quality: {final_quality.value}")
    else:
        print("\nFinal Lead Quality: Not enough information")

    action = determine_action(result, final_quality)

    print(f"Action: {action.value}")
    execute_action(action,result)
    

client = OpenAI(api_key=api_key)

user_input = input("\nYou: ")

result = qualify_lead(client, user_input)

handle_qualify(result)