import wikipediaapi


def search_wikipedia(query: str) -> dict:
    """
    Search Wikipedia and return an article summary.
    """

    wiki = wikipediaapi.Wikipedia(
        user_agent="ResearchMateAI/1.0 (research assistant)",
        language="en"
    )

    page = wiki.page(query)

    if not page.exists():
        return {
            "success": False,
            "query": query,
            "result": "No Wikipedia article found."
        }

    return {
        "success": True,
        "title": page.title,
        "summary": page.summary[:4000],
        "source": page.fullurl
    }