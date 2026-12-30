import webbrowser
# from urllib.parse import quote_plus

def search(query):
    webbrowser.open(f"https://www.google.com/search?q={query}")
    return f"Searching for '{query}'."