import sys
import time
from scraper.google_maps_scraper import scrape_google_maps, save_to_csv
from processing.clean_data import clean_data
from processing.export_excel import export_to_excel

def run_pipeline(keyword: str, max_results: int = 10):
    """
    Full pipeline:
    1. Scrape Google Maps
    2. Clean data
    3. Export to Excel
    """

    print("\n" + "="*50)
    print(f"🚀 LEAD GENERATION PIPELINE STARTED")
    print(f"🔍 Keyword: {keyword}")
    print(f"📊 Max Results: {max_results}")
    print("="*50 + "\n")

    # ── Step 1: Scrape ────────────────────────────────────
    print("📍 STEP 1: Scraping Google Maps...")
    start = time.time()
    data = scrape_google_maps(keyword, max_results)
    raw_file = save_to_csv(data, keyword)
    print(f"⏱ Scraping done in {round(time.time()-start, 2)}s\n")

    # ── Step 2: Clean ─────────────────────────────────────
    print("🧹 STEP 2: Cleaning Data...")
    df, cleaned_file = clean_data(raw_file)
    print(f"⏱ Cleaning done\n")

    # ── Step 3: Export ────────────────────────────────────
    print("📊 STEP 3: Exporting to Excel...")
    excel_file = export_to_excel(cleaned_file)
    print(f"⏱ Export done\n")

    # ── Summary ───────────────────────────────────────────
    print("\n" + "="*50)
    print(f"✅ PIPELINE COMPLETE!")
    print(f"📊 Total Leads: {len(df)}")
    print(f"🔥 Hot Leads: {len(df[df['Lead Status'] == '🔥 Hot Lead'])}")
    print(f"🌐 Has Website: {len(df[df['Lead Status'] == 'Has Website'])}")
    print(f"💾 Excel File: {excel_file}")
    print("="*50 + "\n")


if __name__ == "__main__":
    # Get keyword from command line or use default
    if len(sys.argv) > 1:
        keyword = " ".join(sys.argv[1:])
    else:
        keyword = "salons Indore"  # default

    run_pipeline(keyword, max_results=10)
    