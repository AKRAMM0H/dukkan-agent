"""Lab 1a: the greeter agent builds and replies (scripted model, no keys)."""

from google.genai import types

from dukkan.testing import ScriptedLlm, call, run_turns, text


def _tool_responses(events, name):
    out = []
    for ev in events:
        for p in (ev.content.parts if ev.content else []) or []:
            if p.function_response and p.function_response.name == name:
                out.append(p.function_response.response)
    return out


async def test_greeter_builds_and_replies():
    from dukkan_greeter.agent import root_agent

    root_agent.model = ScriptedLlm(replies=[text("Ahlan! You asked about DK-10482.")], requests=[])
    events, _, _ = await run_turns(root_agent, ["fein DK-10482?"])
    assert events[-1].content.parts[0].text.startswith("Ahlan")


