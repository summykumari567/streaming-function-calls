from stream import stream_tool_calls
from tools import tools

def on_partial(tid, args):
    print(f"[Partial Update] Tool {tid}: {args}")

def main():
    messages = [
        {"role": "user", "content": "What's the weather in Chennai?"}
    ]

    result = stream_tool_calls(messages, tools, on_partial)

    print("\nFinal Tool Calls:")
    print(result)

if __name__ == "__main__":
    main()