#!/usr/bin/env python3
"""Scrape MIT NSE faculty list"""

import requests
from bs4 import BeautifulSoup
import re

def scrape_mit_nse_faculty():
    url = "https://nse.mit.edu/people/?people_type=faculty"

    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'
    }

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')

    # Look for faculty names in various possible patterns
    faculty = []

    # Pattern 1: Look for name elements
    names = soup.find_all(['h3', 'h2', 'h4'], class_=re.compile('name|title', re.I))
    for name in names:
        text = name.get_text(strip=True)
        if text and len(text.split()) >= 2:  # At least first and last name
            faculty.append(text)

    # Pattern 2: Look for links to faculty pages
    links = soup.find_all('a', href=re.compile('/people/faculty/', re.I))
    for link in links:
        text = link.get_text(strip=True)
        if text and len(text.split()) >= 2:
            if text not in faculty:
                faculty.append(text)

    # Pattern 3: Look for any person cards/profiles
    cards = soup.find_all(['div', 'article'], class_=re.compile('person|profile|faculty|card', re.I))
    for card in cards:
        name_elem = card.find(['h3', 'h2', 'h4', 'p'], class_=re.compile('name', re.I))
        if name_elem:
            text = name_elem.get_text(strip=True)
            if text and len(text.split()) >= 2 and text not in faculty:
                faculty.append(text)

    return faculty

if __name__ == "__main__":
    # Save HTML for inspection first
    print("Fetching page...")
    import requests
    response = requests.get("https://nse.mit.edu/people/?people_type=faculty")
    with open('nse_faculty_debug.html', 'w') as f:
        f.write(response.text)
    print("Saved to nse_faculty_debug.html")

    # Try to parse
    faculty_list = scrape_mit_nse_faculty()

    if faculty_list:
        print("\nMIT NSE Faculty:")
        print("=" * 50)
        for i, name in enumerate(faculty_list, 1):
            print(f"{i}. {name}")
        print(f"\nTotal: {len(faculty_list)} faculty members")
    else:
        print("\nNo faculty found - page structure may have changed")
        print("Check nse_faculty_debug.html for structure")
