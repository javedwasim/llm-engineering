from bs4 import BeautifulSoup
import requests

# Headers to simulate a real web browser
HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


def get_website_content(url):
    """
    Fetch the webpage title and content.
    Only the first 2,000 characters are returned.
    """

    response = requests.get(url, headers=HEADERS)

    soup = BeautifulSoup(response.content, "html.parser")

    title = soup.title.string if soup.title else "No Title"

    if soup.body:

        # Remove unwanted HTML elements
        for tag in ["script", "style", "img", "input"]:
            for element in soup.find_all(tag):
                element.decompose()

        content = soup.body.get_text(separator="\n", strip=True)

    else:
        content = ""

    return f"{title}\n\n{content}"[:2000]


def get_website_links(url):
    """
    Return all links from the webpage.
    """

    response = requests.get(url, headers=HEADERS)

    soup = BeautifulSoup(response.content, "html.parser")

    links = []

    for link in soup.find_all("a"):
        href = link.get("href")

        if href:
            links.append(href)

    return links