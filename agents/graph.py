"""
LangGraph graph for the deep researcher.

Nodes
-----
decompose   → splits the question into sub-questions
research    → fan-out: one ReAct agent per sub-question (parallel map)
synthesize  → merges all findings into a final report

State
-----
DeepResearchState holds everything passed between nodes.
"""
from __future__ import annotations

import json
import re
from typing import Annotated, Any, TypedDict

from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.graph import END, StateGraph
from langgraph.prebuilt import create_react_agent

from agents.prompts import DECOMPOSE_SYSTEM, RESEARCHER_SYSTEM, SYNTHESIZER_SYSTEM
from agents.tools import ALL_TOOLS


# ---------------------------------------------------------------------------
# State
# ---------------------------------------------------------------------------

def _merge_list(a: list, b: list) -> list:
    return a + b


class DeepResearchState(TypedDict):
    question: str
    sub_questions: list[str]
    findings: Annotated[list[str], _merge_list]   # accumulated by parallel branches
    report: str
    messages: list[Any]


# ---------------------------------------------------------------------------
# LLM
# ---------------------------------------------------------------------------

def _llm(*, tools: bool = False) -> ChatAnthropic:
    llm = ChatAnthropic(model="claude-sonnet-4-6", temperature=0)
    if tools:
        return llm.bind_tools(ALL_TOOLS)
    return llm


# ---------------------------------------------------------------------------
# Node: decompose
# ---------------------------------------------------------------------------

def decompose_node(state: DeepResearchState) -> dict:
    """Ask the LLM to break the question into 3-5 sub-questions."""
    llm = _llm()
    response = llm.invoke(
        [
            SystemMessage(content=DECOMPOSE_SYSTEM),
            HumanMessage(content=state["question"]),
        ]
    )
    raw = response.content.strip()

    # Strip ```json fences if present
    raw = re.sub(r"^```(?:json)?\s*", "", raw, flags=re.MULTILINE)
    raw = re.sub(r"\s*```$", "", raw, flags=re.MULTILINE)

    try:
        data = json.loads(raw)
        sub_qs = data.get("sub_questions", [])
    except json.JSONDecodeError:
        # Fallback: try to extract quoted strings
        sub_qs = re.findall(r'"([^"]{10,})"', raw)

    sub_qs = sub_qs[:5] if sub_qs else [state["question"]]
    print(f"\n[decompose] {len(sub_qs)} sub-questions identified.")
    for i, sq in enumerate(sub_qs, 1):
        print(f"  {i}. {sq}")

    return {"sub_questions": sub_qs}


# ---------------------------------------------------------------------------
# Node factory: research (one per sub-question)
# ---------------------------------------------------------------------------

def _make_research_node(sub_question: str):
    """Returns a LangGraph node function that researches one sub-question."""

    def research_node(state: DeepResearchState) -> dict:
        print(f"\n[research] Sub-question: {sub_question[:80]}…")
        agent = create_react_agent(
            model=ChatAnthropic(model="claude-sonnet-4-6", temperature=0),
            tools=ALL_TOOLS,
            prompt=RESEARCHER_SYSTEM,
        )
        result = agent.invoke(
            {"messages": [HumanMessage(content=sub_question)]}
        )
        # Last message is the final answer
        final_msg = result["messages"][-1].content
        print(f"[research] Done — {len(final_msg)} chars")
        return {"findings": [final_msg]}

    research_node.__name__ = f"research_{re.sub(r'[^a-z0-9]', '_', sub_question[:30].lower())}"
    return research_node


# ---------------------------------------------------------------------------
# Node: synthesize
# ---------------------------------------------------------------------------

def synthesize_node(state: DeepResearchState) -> dict:
    print(f"\n[synthesize] Merging {len(state['findings'])} finding blocks…")
    llm = _llm()

    context = f"ORIGINAL QUESTION:\n{state['question']}\n\n"
    context += "RESEARCH FINDINGS:\n\n"
    for i, f in enumerate(state["findings"], 1):
        context += f"--- Finding block {i} ---\n{f}\n\n"

    response = llm.invoke(
        [
            SystemMessage(content=SYNTHESIZER_SYSTEM),
            HumanMessage(content=context),
        ]
    )
    return {"report": response.content}


# ---------------------------------------------------------------------------
# Graph builder
# ---------------------------------------------------------------------------

def build_graph() -> Any:
    """
    Build and compile the LangGraph graph.

    Because sub-questions aren't known until runtime (after decompose runs),
    we use a two-phase approach:
      1. Run decompose synchronously to get sub-questions.
      2. Dynamically create research nodes and run them.
      3. Run synthesize.

    Since LangGraph requires the graph topology to be fixed at compile time,
    we wrap the dynamic fan-out inside a single "research_all" node that
    runs the per-sub-question ReAct agents sequentially (or in threads).
    """

    def research_all_node(state: DeepResearchState) -> dict:
        """Run one ReAct research agent per sub-question, collect all findings."""
        all_findings: list[str] = []
        for sq in state["sub_questions"]:
            node_fn = _make_research_node(sq)
            result = node_fn(state)
            all_findings.extend(result["findings"])
        return {"findings": all_findings}

    sg = StateGraph(DeepResearchState)
    sg.add_node("decompose", decompose_node)
    sg.add_node("research_all", research_all_node)
    sg.add_node("synthesize", synthesize_node)

    sg.set_entry_point("decompose")
    sg.add_edge("decompose", "research_all")
    sg.add_edge("research_all", "synthesize")
    sg.add_edge("synthesize", END)

    return sg.compile()
