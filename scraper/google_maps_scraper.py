from playwright.sync_api import sync_playwright
import pandas as pd
import time
import os

def scrape_google_maps(keyword: str, max_results: int = 10):
    results = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        print(f"🔍 Searching for: {keyword}")
        page.goto(f"https://www.google.com/maps/search/{keyword.replace(' ', '+')}")
        time.sleep(8)

        # STEP 1 — Collect all URLs first
        links = page.locator('a[href*="/maps/place/"]').all()
        urls = []
        for link in links[:max_results]:
            href = link.get_attribute("href")
            if href:
                urls.append(href)

        print(f"✅ Collected {len(urls)} URLs")

        # STEP 2 — Visit each URL individually
        for url in urls:
            try:
                page.goto(url)
                time.sleep(4)

                # Business Name
                name = page.locator('h1').first.inner_text() if page.locator('h1').count() > 0 else "N/A"

                # Rating
                rating = page.locator('//div[@role="img" and contains(@aria-label, "stars")]').first.get_attribute("aria-label") if page.locator('//div[@role="img" and contains(@aria-label, "stars")]').count() > 0 else "N/A"

                # Address
                address = page.locator('//button[@data-item-id="address"]').first.inner_text() if page.locator('//button[@data-item-id="address"]').count() > 0 else "N/A"

                # Phone
                phone = page.locator('//button[contains(@data-item-id,"phone")]').first.inner_text() if page.locator('//button[contains(@data-item-id,"phone")]').count() > 0 else "N/A"

                # Website
                website = page.locator('//a[@data-item-id="authority"]').first.get_attribute("href") if page.locator('//a[@data-item-id="authority"]').count() > 0 else "N/A"

                # Category
                category = page.locator('//button[contains(@jsaction, "category")]').first.inner_text() if page.locator('//button[contains(@jsaction, "category")]').count() > 0 else "N/A"

                results.append({
                    "Name": name,
                    "Rating": rating,
                    "Category": category,
                    "Address": address,
                    "Phone": phone,
                    "Website": website,
                    "Keyword": keyword
                })

                print(f"✅ Scraped: {name}")

            except Exception as e:
                print(f"⚠️ Skipped: {e}")
                continue

        browser.close()

    return results


def save_to_csv(data: list, keyword: str):
    os.makedirs("data/raw", exist_ok=True)
    filename = f"data/raw/{keyword.replace(' ', '_')}.csv"
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False)
    print(f"💾 Saved {len(data)} records to {filename}")
    return filename


if __name__ == "__main__":
    keyword = "salons Indore"
    data = scrape_google_maps(keyword, max_results=10)
    save_to_csv(data, keyword)