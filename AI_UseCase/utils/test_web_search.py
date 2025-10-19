from utils.web_search import search_web, format_search_results, should_search_web, get_web_context

def run_tests():
    q = "latest python release 2025"
    print("should_search_web:", should_search_web(q))
    try:
        results = search_web(q, max_results=2)
        print("raw results:", results)
        print("\nFormatted results:\n", format_search_results(results))
        print("\nWeb context:\n", get_web_context(q))
    except Exception as e:
        print("Error running web search test:", e)

if __name__ == "__main__":
    run_tests()