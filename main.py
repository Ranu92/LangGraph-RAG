"""
Terminal CLI for the LangGraph RAG agent.
Usage: python main.py        (interactive chat)
       python main.py "What is RAG?"   (single question)
"""
import sys

from langchain_core.messages import AIMessage, HumanMessage

from agent import MessagesState, agent

# Windows terminals default to cp1252, which can't print some characters the
# model returns (e.g. non-breaking hyphens). Force UTF-8 output.
try:
    sys.stdout.reconfigure(encoding="utf-8")
except (AttributeError, ValueError):
    pass


def ask(question: str) -> str:
    """Run the agent on one question and return its final answer."""
    initial_state: MessagesState = {
        "messages": [HumanMessage(content=question)],
        "llm_calls": 0,
    }
    result = agent.invoke(initial_state)

    for msg in reversed(result["messages"]):
        if isinstance(msg, AIMessage) and not msg.tool_calls:
            return msg.content
    return "(no answer)"


def main():
    # Single-shot mode: question passed as a CLI argument.
    if len(sys.argv) > 1:
        question = " ".join(sys.argv[1:])
        print(ask(question))
        return

    # Interactive mode.
    print("LangGraph RAG agent — type 'exit' or 'quit' to leave.\n")
    while True:
        try:
            question = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if question.lower() in {"exit", "quit"}:
            break
        if not question:
            continue
        print(f"Agent: {ask(question)}\n")


if __name__ == "__main__":
    main()
