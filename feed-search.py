from fastmcp import FastMCP
import feedparser

mcp = FastMCP(name="mcpfeed-search")

@mcp.tool()
def search_feeds(query: str, max_results: int = 5) -> list:
    """
    Search for MCP feeds based on a query string.

    Args:
        query (str): The search query.
        max_results (int): The maximum number of results to return.
    Returns:
        list: A list of dictionaries containing feed entries that match the query.      
        """
    # For demonstration purposes, we'll use a static list of feed URLs.
    feed = feedparser.parse("https://www.freecodecamp.org/news/rss")

    results = []
    for entry in feed.entries:
        if query.lower() in entry.title.lower() or query.lower() in entry.description.lower():
            results.append({
                "title": entry.title,
                "link": entry.link,
                "description": entry.description
            })
        if len(results) >= max_results:
            break

    return results

if __name__ == "__main__":
    mcp.run(transport="http")
