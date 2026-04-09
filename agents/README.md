# Deep Researcher — LangGraph Agent

A multi-step research agent powered by **LangGraph** and **Claude claude-sonnet-4-6** that:

1. **Decomposes** a question into 3-5 concrete sub-questions
2. **Researches** each sub-question with a dedicated ReAct agent (web search + full URL fetch)
3. **Synthesizes** a cited, skeptical report with a Confidence & Gaps section

---

## Architecture

```
question
   │
   ▼
┌──────────┐     sub_questions      ┌──────────────┐
│ decompose│ ──────────────────────▶│ research_all │
└──────────┘                        │              │
                                    │ per sub-q:   │
                                    │  ReAct agent │
                                    │  web_search  │
                                    │  web_fetch   │
                                    │  bash / fs   │
                                    └──────┬───────┘
                                           │ findings[]
                                           ▼
                                    ┌──────────────┐
                                    │  synthesize  │
                                    └──────┬───────┘
                                           │ report
                                           ▼
                                         END
```

### Nodes

| Node | File | Description |
|------|------|-------------|
| `decompose` | `src/graph.py` | Calls Claude to split the question into sub-questions (JSON output) |
| `research_all` | `src/graph.py` | Runs one `create_react_agent` per sub-question |
| `synthesize` | `src/graph.py` | Merges all findings into a structured report |

### Tools (`src/tools.py`)

| Tool | Description |
|------|-------------|
| `bash` | Execute shell commands |
| `read` | Read a file (with optional line range) |
| `write` | Write/overwrite a file |
| `edit` | String-replace edit in a file |
| `glob` | Expand glob patterns |
| `grep` | Regex search across files |
| `web_search` | DuckDuckGo search (no API key needed) |
| `web_fetch` | Fetch & strip HTML from any URL |

---

## Setup

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY="sk-ant-..."
```

## Usage

```bash
# Run from the project root
python -m src.agent "What are the security implications of WebAssembly in browsers?"

# Or import in code
from src.graph import build_graph
graph = build_graph()
result = graph.invoke({"question": "...", "messages": []})
print(result["report"])
```

## Customization

- **Add tools** — define a new `@tool` in `src/tools.py` and add it to `ALL_TOOLS`.
- **Change model** — update the `model=` string in `src/graph.py → _llm()`.
- **Parallelise research** — replace the `for` loop in `research_all_node` with `concurrent.futures.ThreadPoolExecutor`.
- **Swap search engine** — replace the DuckDuckGo POST in `web_search` with any API (Brave, Tavily, SerpAPI).

## Parallel Research (optional)

To run sub-questions in parallel, replace the loop in `research_all_node` (`src/graph.py`):

```python
from concurrent.futures import ThreadPoolExecutor, as_completed

def research_all_node(state):
    def run(sq):
        return _make_research_node(sq)(state)["findings"]

    with ThreadPoolExecutor(max_workers=4) as ex:
        futures = [ex.submit(run, sq) for sq in state["sub_questions"]]
        all_findings = [f for fut in as_completed(futures) for f in fut.result()]
    return {"findings": all_findings}
```
