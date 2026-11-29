"""A scripted stand-in for a real model, for tests that run without API keys.

ScriptedLlm returns a fixed list of replies, one per model call. A reply is
either text or a tool call. This lets tests check the agent's wiring (tools,
confirmation, state) without a network connection or a key.
"""
from typing import AsyncGenerator

from google.adk.models.base_llm import BaseLlm
from google.adk.models.llm_request import LlmRequest
from google.adk.models.llm_response import LlmResponse
from google.genai import types


def text(t: str) -> types.Content:
    return types.Content(role="model", parts=[types.Part(text=t)])


def call(name: str, **args) -> types.Content:
    return types.Content(role="model", parts=[types.Part(function_call=types.FunctionCall(name=name, args=args))])


class ScriptedLlm(BaseLlm):
    model: str = "scripted"
    replies: list = []
    requests: list = []

    async def generate_content_async(
        self, llm_request: LlmRequest, stream: bool = False
    ) -> AsyncGenerator[LlmResponse, None]:
        self.requests.append(llm_request)
        if not self.replies:
            yield LlmResponse(content=text("(no more scripted replies)"))
            return
        yield LlmResponse(content=self.replies.pop(0))


async def run_turns(agent, messages, app_name="test"):
    """Send user messages to an agent in one session; return all events."""
    from google.adk.runners import Runner
    from google.adk.sessions import InMemorySessionService

    service = InMemorySessionService()
    runner = Runner(app_name=app_name, agent=agent, session_service=service)
    session = await service.create_session(app_name=app_name, user_id="u1")
    events = []
    for m in messages:
        msg = m if isinstance(m, types.Content) else types.Content(role="user", parts=[types.Part(text=m)])
        async for ev in runner.run_async(user_id="u1", session_id=session.id, new_message=msg):
            events.append(ev)
    return events, session.id, service
