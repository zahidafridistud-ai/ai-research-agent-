"""A free web search tool (DuckDuckGo) that the agent can use."""

from crewai.tools import tool
from ddgs import DDGS

MAX_SEARCHES = 3      # searches allowed per report
MAX_RESULTS = 5       # results returned per search
SNIPPET_LENGTH = 300  # characters kept from each result (saves Groq tokens)


def create_search_tool(sources: dict):
    """Build a new search tool. Every link it finds is saved in `sources`."""

    @tool("web_search", max_usage_count=MAX_SEARCHES)
    def web_search(query: str) -> str:
        """Search the web. Input is a short search query. Returns titles, links and summaries."""
        try:
            results = DDGS().text(query, max_results=MAX_RESULTS)
        except Exception as error:
            return f"Search failed: {error}. Try a different query."

        if not results:
            return "No results found. Try a different query."

        lines = []
        for result in results:
            title = result.get("title", "No title")
            link = result.get("href", "")
            summary = result.get("body", "")[:SNIPPET_LENGTH]
            if link:
                sources[link] = title
            lines.append(f"Title: {title}\nLink: {link}\nSummary: {summary}")
        return "\n\n".join(lines)

    return web_search
