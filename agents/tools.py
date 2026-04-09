"""
Tool definitions — all tools the deep researcher can invoke.
Each tool is a standard LangChain / LangGraph StructuredTool.
"""
import subprocess
import glob as _glob
import re
import os
from pathlib import Path
from typing import Optional

import httpx
from langchain_core.tools import tool


# ---------------------------------------------------------------------------
# Shell / filesystem
# ---------------------------------------------------------------------------

@tool
def bash(command: str, timeout: int = 30) -> str:
    """Execute a bash command and return combined stdout + stderr.

    Use for running scripts, installing packages, or any shell operation.
    """
    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        out = result.stdout + result.stderr
        return out.strip() or "(no output)"
    except subprocess.TimeoutExpired:
        return f"Command timed out after {timeout}s"
    except Exception as exc:
        return f"Error: {exc}"


@tool
def read(path: str, start_line: int = 1, end_line: Optional[int] = None) -> str:
    """Read a file from disk, optionally between start_line and end_line (1-indexed)."""
    try:
        lines = Path(path).read_text(errors="replace").splitlines()
        sl = max(1, start_line) - 1
        el = end_line if end_line else len(lines)
        return "\n".join(lines[sl:el])
    except FileNotFoundError:
        return f"File not found: {path}"
    except Exception as exc:
        return f"Error reading {path}: {exc}"


@tool
def write(path: str, content: str) -> str:
    """Write (overwrite) content to a file at the given path."""
    try:
        p = Path(path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content)
        return f"Written {len(content)} chars to {path}"
    except Exception as exc:
        return f"Error writing {path}: {exc}"


@tool
def edit(path: str, old_str: str, new_str: str) -> str:
    """Replace the FIRST occurrence of old_str with new_str in a file."""
    try:
        original = Path(path).read_text()
        if old_str not in original:
            return f"old_str not found in {path}"
        updated = original.replace(old_str, new_str, 1)
        Path(path).write_text(updated)
        return f"Replaced in {path}"
    except FileNotFoundError:
        return f"File not found: {path}"
    except Exception as exc:
        return f"Error: {exc}"


@tool
def glob(pattern: str, base_dir: str = ".") -> str:
    """Expand a glob pattern relative to base_dir and return matching paths."""
    matches = _glob.glob(os.path.join(base_dir, pattern), recursive=True)
    return "\n".join(sorted(matches)) if matches else "(no matches)"


@tool
def grep(pattern: str, path: str, context_lines: int = 2) -> str:
    """Search for a regex pattern in a file or directory (recursive).

    Returns up to 100 matching lines with context_lines of surrounding context.
    """
    try:
        flags = re.IGNORECASE
        regex = re.compile(pattern, flags)
        results: list[str] = []
        targets = (
            [Path(path)]
            if Path(path).is_file()
            else list(Path(path).rglob("*"))
        )
        for p in targets:
            if not p.is_file():
                continue
            try:
                lines = p.read_text(errors="replace").splitlines()
            except Exception:
                continue
            for i, line in enumerate(lines):
                if regex.search(line):
                    start = max(0, i - context_lines)
                    end = min(len(lines), i + context_lines + 1)
                    block = [f"{p}:{j+1}: {lines[j]}" for j in range(start, end)]
                    results.append("\n".join(block))
                    if len(results) >= 100:
                        break
            if len(results) >= 100:
                break
        return "\n---\n".join(results) if results else "(no matches)"
    except Exception as exc:
        return f"Error: {exc}"


# ---------------------------------------------------------------------------
# Web
# ---------------------------------------------------------------------------

@tool
def web_search(query: str, max_results: int = 8) -> str:
    """Search the web via DuckDuckGo (HTML scrape) and return result snippets.

    Returns title, URL, and snippet for each result.
    """
    try:
        headers = {"User-Agent": "Mozilla/5.0 (research-bot)"}
        url = "https://html.duckduckgo.com/html/"
        params = {"q": query, "kl": "us-en"}
        with httpx.Client(follow_redirects=True, timeout=15) as client:
            resp = client.post(url, data=params, headers=headers)
            resp.raise_for_status()
            html = resp.text

        # Extract results with regex (no bs4 dependency required)
        title_re = re.compile(r'class="result__title"[^>]*>.*?<a[^>]*>(.*?)</a>', re.S)
        url_re = re.compile(r'class="result__url"[^>]*>(.*?)</span>', re.S)
        snippet_re = re.compile(r'class="result__snippet"[^>]*>(.*?)</a>', re.S)

        titles = [re.sub(r"<[^>]+>", "", t).strip() for t in title_re.findall(html)]
        urls = [u.strip() for u in url_re.findall(html)]
        snippets = [re.sub(r"<[^>]+>", "", s).strip() for s in snippet_re.findall(html)]

        items = []
        for i, (t, u, s) in enumerate(zip(titles, urls, snippets)):
            if i >= max_results:
                break
            items.append(f"[{i+1}] {t}\n    URL: {u}\n    {s}")

        return "\n\n".join(items) if items else "No results found."
    except Exception as exc:
        return f"Search error: {exc}"


@tool
def web_fetch(url: str, max_chars: int = 12_000) -> str:
    """Fetch the text content of a URL (HTML stripped).

    Truncates at max_chars characters to stay within context limits.
    """
    try:
        headers = {
            "User-Agent": (
                "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                "research-bot/1.0"
            )
        }
        with httpx.Client(follow_redirects=True, timeout=20) as client:
            resp = client.get(url, headers=headers)
            resp.raise_for_status()
            html = resp.text

        # Strip tags, collapse whitespace
        text = re.sub(r"<style[^>]*>.*?</style>", "", html, flags=re.S)
        text = re.sub(r"<script[^>]*>.*?</script>", "", text, flags=re.S)
        text = re.sub(r"<[^>]+>", " ", text)
        text = re.sub(r"[ \t]+", " ", text)
        text = re.sub(r"\n{3,}", "\n\n", text)
        text = text.strip()

        if len(text) > max_chars:
            text = text[:max_chars] + f"\n\n[… truncated at {max_chars} chars]"
        return text
    except Exception as exc:
        return f"Fetch error for {url}: {exc}"


# ---------------------------------------------------------------------------
# Registry
# ---------------------------------------------------------------------------

ALL_TOOLS = [bash, read, write, edit, glob, grep, web_search, web_fetch]
TOOL_MAP = {t.name: t for t in ALL_TOOLS}
