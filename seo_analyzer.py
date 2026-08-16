from bs4 import BeautifulSoup
import os

# HTML files to analyze
html_files = [
    "index.html",
    "organic-honey.html",
    "herbal-tea.html",
    "organic-spices.html",
    "natural-skincare.html"
]


def analyze_page(file_name):

    print("\n" + "=" * 60)
    print("SEO ANALYSIS:", file_name)
    print("=" * 60)

    if not os.path.exists(file_name):
        print("File not found!")
        return

    with open(file_name, "r", encoding="utf-8") as file:
        html = file.read()

    soup = BeautifulSoup(html, "html.parser")

    score = 0
    total = 7

    # 1. Title
    title = soup.find("title")

    if title and title.get_text(strip=True):
        print("1. Title Tag          : PASS")
        score += 1
    else:
        print("1. Title Tag          : FAIL")

    # 2. Meta Description
    description = soup.find(
        "meta",
        attrs={"name": "description"}
    )

    if description and description.get("content"):
        print("2. Meta Description   : PASS")
        score += 1
    else:
        print("2. Meta Description   : FAIL")

    # 3. Meta Keywords
    keywords = soup.find(
        "meta",
        attrs={"name": "keywords"}
    )

    if keywords and keywords.get("content"):
        print("3. Meta Keywords      : PASS")
        score += 1
    else:
        print("3. Meta Keywords      : FAIL")

    # 4. H1
    h1 = soup.find("h1")

    if h1:
        print("4. H1 Heading         : PASS")
        score += 1
    else:
        print("4. H1 Heading         : FAIL")

    # 5. H2
    h2 = soup.find_all("h2")

    if h2:
        print("5. H2 Headings        : PASS")
        score += 1
    else:
        print("5. H2 Headings        : FAIL")

    # 6. Images ALT
    images = soup.find_all("img")

    if images:
        images_with_alt = [
            img for img in images
            if img.get("alt")
        ]

        if len(images) == len(images_with_alt):
            print("6. Image ALT Text     : PASS")
            score += 1
        else:
            print("6. Image ALT Text     : FAIL")
    else:
        print("6. Image ALT Text     : FAIL")

    # 7. Internal Links
    links = soup.find_all("a")

    internal_links = [
        link for link in links
        if link.get("href")
        and not link["href"].startswith("http")
        and not link["href"].startswith("mailto:")
        and not link["href"].startswith("#")
    ]

    if internal_links:
        print("7. Internal Links     : PASS")
        score += 1
    else:
        print("7. Internal Links     : FAIL")

    # Final Score
    percentage = (score / total) * 100

    print("-" * 60)
    print("SEO SCORE:", f"{percentage:.0f}/100")
    print("-" * 60)


# Analyze all pages
for page in html_files:
    analyze_page(page)