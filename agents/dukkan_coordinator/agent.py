"""Lab 2c: Dukkan as a team — one coordinator and three specialists.

    dukkan_coordinator (no tools: it only routes)
      ├── order_agent       get_order_status                          read-only
      ├── returns_agent     search_policies, create_return_request    writes need confirmation
      └── complaints_agent  the Lab 2b plan-and-execute workflow      tickets need confirmation

The coordinator hands the conversation to one specialist with ADK's built-in
transfer_to_agent (ADK adds it automatically when an agent has sub_agents).
The coordinator reads each specialist's description to decide, so write
descriptions with examples, including Arabic and Franco-Arabic ones.

The specialists use SPECIALIST_MODEL if it is set in .env; the coordinator
uses DUKKAN_MODEL.
"""
from google.adk import Agent
from google.adk.tools import FunctionTool  # noqa: F401  (for create_return_request)
from google.genai import types

from dukkan.config import get_model
from dukkan.tools import create_return_request, get_order_status, search_policies  # noqa: F401
from dukkan_complaints.agent import build_complaint_flow  # noqa: F401

LANGUAGE_RULE = "Reply in the customer's language style: English, Arabic, Egyptian dialect or Franco-Arabic."
HAND_BACK_RULE = "If the customer asks about something outside your job, transfer back to dukkan_coordinator."


# TODO (Lab 2c, step 1): give each specialist its tools and a three-line instruction
# that ends with LANGUAGE_RULE and HAND_BACK_RULE. Improve the descriptions too.
#   order_agent:      tools=[get_order_status]                       (read-only)
#   returns_agent:    tools=[search_policies,
#                            FunctionTool(create_return_request, require_confirmation=True)]
#   complaints_agent: tools=[build_complaint_flow(name="complaint_flow", model=...)]
#                     (the Lab 2b workflow, used as a tool: ADK can't hand a
#                     conversation to a Workflow directly, but an agent can call it)


def build_order_agent(model=None) -> Agent:
    return Agent(
        name="order_agent",
        model=model or get_model("SPECIALIST_MODEL"),
        description="Answers questions about orders.",
        instruction="TODO",
        tools=[],
    )


def build_returns_agent(model=None) -> Agent:
    return Agent(
        name="returns_agent",
        model=model or get_model("SPECIALIST_MODEL"),
        description="Handles returns.",
        instruction="TODO",
        tools=[],
    )


def build_complaints_agent(model=None) -> Agent:
    return Agent(
        name="complaints_agent",
        model=model or get_model("SPECIALIST_MODEL"),
        description="Handles complaints.",
        instruction="TODO",
        tools=[],
    )


# TODO (Lab 2c, step 2): write the coordinator's instruction. It must:
#   - read the message and transfer to exactly one specialist
#   - never answer order or policy questions itself ("you never answer; you only route")
#   - route by meaning in English, Arabic, Egyptian dialect and Franco-Arabic
#   - ask one clarifying question if it really can't tell (stretch task)
COORDINATOR_INSTRUCTION = """You are the front desk of Dukkan's customer support."""


def build_coordinator(model=None, specialist_model=None) -> Agent:
    return Agent(
        name="dukkan_coordinator",
        model=model or get_model(),
        description="Routes each Dukkan customer message to the order, returns or complaints specialist.",
        instruction=COORDINATOR_INSTRUCTION,
        sub_agents=[
            build_order_agent(specialist_model),
            build_returns_agent(specialist_model),
            build_complaints_agent(specialist_model),
        ],
        generate_content_config=types.GenerateContentConfig(temperature=0),
    )


root_agent = build_coordinator()
