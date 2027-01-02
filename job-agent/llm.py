
import json
import os
from types import SimpleNamespace as NS

import ollama


def _tool(name, description, key, schema):
    return {
        "type": "function",
        "function": {
            "name": name,
            "description": description,
            "parameters": {
                "type": "object",
                "properties": {key: schema},
                "required": [key],
            },
        },
    }


TOOLS = [
    _tool(
        "find_evidence",
        "Get resume lines that mention a skill.",
        "skill",
        {"type": "string"},
    ),
    _tool(
        "report_unlisted",
        "Report job requirements missing from the match.",
        "skills",
        {"type": "array", "items": {"type": "string"}},
    ),
]


def chat(model, messages, functions):
    """Use Groq in deployment or local Ollama otherwise."""

    use_tools = bool(functions)

    # Local Ollama
    if not os.getenv("GROQ_API_KEY"):
        kwargs = {
            "model": model,
            "messages": messages,
            "think": False,
            "options": {"num_ctx": 16384},
        }

        if use_tools:
            kwargs["tools"] = functions

        return ollama.chat(**kwargs).message

    # Cloud Groq
    from groq import Groq

    sent = []
    ids = []

    for m in messages:
        if isinstance(m, NS):
            sent.append(m.raw)
            ids = [
                c["id"]
                for c in m.raw.get("tool_calls", [])
            ]

        elif m["role"] == "tool":
            sent.append({
                "role": "tool",
                "tool_call_id": ids.pop(0),
                "content": m["content"],
            })

        else:
            sent.append(m)

    request = {
        "model": os.getenv(
            "GROQ_MODEL",
            "openai/gpt-oss-20b"
        ),
        "messages": sent,
    }

    # Only provide tools when the agent is allowed to use them.
    if use_tools:
       request["tools"] = TOOLS
       request["tool_choice"] = "auto"
       request["parallel_tool_calls"] = False

    reply = Groq().chat.completions.create(
        **request
    ).choices[0].message

    calls = reply.tool_calls or []

    raw = {
        "role": "assistant",
        "content": reply.content or "",
    }

    if calls:
        raw["tool_calls"] = [
            c.model_dump() for c in calls
        ]

    return NS(
        raw=raw,
        content=reply.content,
        tool_calls=[
            NS(
                function=NS(
                    name=c.function.name,
                    arguments=json.loads(
                        c.function.arguments or "{}"
                    ),
                )
            )
            for c in calls
        ],
    )
