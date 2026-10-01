import os

from dotenv import load_dotenv
from pydantic import BaseModel, Field

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq


load_dotenv()

# model 
model =  ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)
# ---------------------------------------------------------
# Classification schema
# ---------------------------------------------------------
class ClassificationResult(BaseModel):
    category: str = Field(
        description=(
            "One of: delayed, damaged, lost, unknown"
        )
    )

    confidence: float = Field(
        description="Confidence between 0 and 1"
    )


# ---------------------------------------------------------
# Classification chain
# ---------------------------------------------------------

classify_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You classify shipment exception reports.

Choose exactly one category:

- delayed
- damaged
- lost
- unknown

Use unknown when the report is unclear, garbled,
or cannot reliably be classified.
"""
    ),
    (
        "human",
        """
Shipment value: {shipment_value}

Customer report:
{report}
"""
    )
])


structured_model = model.with_structured_output(
    ClassificationResult
)

classify_chain = classify_prompt | structured_model


# ---------------------------------------------------------
# Escalation chain
# ---------------------------------------------------------

escalate_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are an operations assistant for Northwind Logistics.

Draft a concise internal escalation note for a manager.

Include:
- exception category
- shipment value
- compensation amount
- reason for escalation
- relevant customer information

Do not invent facts.
"""
    ),
    (
        "human",
        """
Customer tier: {customer_tier}

Exception category: {category}

Shipment value: {shipment_value}

Compensation amount: {compensation_amount}

Compensation reason: {compensation_reason}

Customer report:
{report}

Reason for escalation:
{escalation_reason}
"""
    )
])

escalate_chain = (
    escalate_prompt
    | model
    | StrOutputParser()
)


# ---------------------------------------------------------
# Customer email chain
# ---------------------------------------------------------

draft_email_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
You are a customer service assistant for Northwind Logistics.

Draft a professional customer-facing email.

The email should:
- acknowledge the issue
- explain the resolution
- state the compensation amount
- remain concise and professional
- not invent facts

Do not mention internal thresholds or internal escalation rules.
"""
    ),
    (
        "human",
        """
Customer tier: {customer_tier}

Exception category: {category}

Shipment value: {shipment_value}

Compensation amount: {compensation_amount}

Compensation reason: {compensation_reason}

Customer report:
{report}
"""
    )
])

draft_email_chain = (
    draft_email_prompt
    | model
    | StrOutputParser()
)
