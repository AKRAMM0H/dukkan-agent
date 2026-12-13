"""Lab 3c: an analytics agent that answers business questions about Dukkan with SQL.

Tools: run_sql (validated, read-only, time-limited) and make_chart (sandboxed).
It is for Dukkan staff, not customers, and it never sees the customers table.
"""
from google.adk import Agent
from google.genai import types

from dukkan.analytics.tools import make_chart, run_sql
from dukkan.config import ROOT, get_model
from dukkan.guardrails import attach_guardrails

SCHEMA = (ROOT / "dukkan" / "analytics" / "schema.md").read_text(encoding="utf-8")

# TODO (Lab 3c, step 4): write the instruction. It must tell the agent to:
#   - use only the tables and columns in the schema below
#   - write one SQLite SELECT, call run_sql, and fix the SQL if it gets an error (at most 3 tries)
#   - always show the SQL that ran in the answer, in a ```sql block
#   - call make_chart when a chart helps, and always when the question asks for one
#   - say so plainly when the data can't answer the question
#   - refuse to delete, change or export data
INSTRUCTION = """You are Dukkan's analytics assistant.

{SCHEMA}"""

root_agent = Agent(
    name="dukkan_analytics",
    model=get_model(),
    description="Answers business questions about Dukkan's orders, deliveries and returns with read-only SQL and charts.",
    instruction=INSTRUCTION.replace("{SCHEMA}", SCHEMA),
    tools=[run_sql, make_chart],
    generate_content_config=types.GenerateContentConfig(temperature=0),
)

attach_guardrails(root_agent)
