import json
import os
from types import SimpleNamespace as NS

import ollama


def _tool(name, description, key, schema):
    return {"type": "function", "function": {
        "name": name, "description": description,
        "parameters": {"type": "object", "properties": {key: schema}, "required": [key]},
    }}


TOOLS = [
    _tool("find_evidence", "Get resume lines that mention a skill.",
          "skill", {"type": "string"}),
    _tool("report_unlisted", "Report job requirements missing from the match.",
          "skills", {"type": "array", "items": {"type": "string"}}),
]


def chat(model, messages, functions):
    """Use Groq when GROQ_API_KEY is set, otherwise local Ollama."""
    if not os.getenv("GROQ_API_KEY"):
        return ollama.chat(model=model, messages=messages, tools=functions,
                           think=False, options={"num_ctx": 16384}).message

    from groq import Groq

    sent, ids = [], []
    for m in messages:
        if isinstance(m, NS):
            sent.append(m.raw)
            ids = [c["id"] for c in m.raw.get("tool_calls", [])]
        elif m["role"] == "tool":
            sent.append({"role": "tool", "tool_call_id": ids.pop(0),
                         "content": m["content"]})
        else:
            sent.append(m)

    reply = Groq().chat.completions.create(
        model=os.getenv("GROQ_MODEL", "openai/gpt-oss-20b"),
        messages=sent, tools=TOOLS,
        tool_choice="auto" if functions else "none",
    ).choices[0].message

    calls = reply.tool_calls or []
    raw = {"role": "assistant", "content": reply.content or ""}
    if calls:
        raw["tool_calls"] = [c.model_dump() for c in calls]
    return NS(raw=raw, content=reply.content, tool_calls=[
        NS(function=NS(name=c.function.name,
                       arguments=json.loads(c.function.arguments or "{}")))
        for c in calls
    ])
