"""
Deep Researcher Agent — entry point.
Run:  python -m src.agent "your research question"
"""
import sys
from agents.graph import build_graph


def main(question: str) -> None:
    graph = build_graph()
    result = graph.invoke({"question": question, "messages": []})
    print("\n" + "=" * 80)
    print("FINAL REPORT")
    print("=" * 80)
    print(result["report"])


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python -m src.agent \"<research question>\"")
        sys.exit(1)
    main(" ".join(sys.argv[1:]))
