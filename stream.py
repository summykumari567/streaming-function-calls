import openai
from partial_json_parser import loads as partial_loads

openai.api_key = "YOUR_API_KEY"


def stream_tool_calls(messages, tools, on_partial=None):
    tool_accum = {}

    stream = openai.chat.completions.create(
        model="gpt-4o",
        messages=messages,
        tools=tools,
        stream=True
    )

    for chunk in stream:
        delta = chunk.choices[0].delta

        if hasattr(delta, "tool_calls") and delta.tool_calls:
            for tc in delta.tool_calls:
                tid = tc.index

                tool_accum.setdefault(tid, {"name": "", "args": ""})

                if tc.function and tc.function.name:
                    tool_accum[tid]["name"] += tc.function.name

                if tc.function and tc.function.arguments:
                    tool_accum[tid]["args"] += tc.function.arguments

                try:
                    partial_args = partial_loads(tool_accum[tid]["args"])
                    if on_partial:
                        on_partial(tid, partial_args)
                except Exception:
                    pass

    return tool_accum