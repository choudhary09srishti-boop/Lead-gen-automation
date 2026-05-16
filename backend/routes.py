from fastapi import APIRouter, BackgroundTasks
from fastapi.responses import FileResponse
from pydantic import BaseModel
import os

from scraper.google_maps_scraper import scrape_google_maps, save_to_csv
from processing.clean_data import clean_data
from processing.export_excel import export_to_excel

router = APIRouter()

class ScrapeRequest(BaseModel):
    keyword: str
    max_results: int = 10

class ScrapeResponse(BaseModel):
    status: str
    keyword: str
    total_leads: int
    hot_leads: int
    has_website: int
    excel_file: str

@router.post("/scrape", response_model=ScrapeResponse)
def scrape_leads(request: ScrapeRequest):
    """
    Receives keyword → runs full pipeline → returns summary
    """

    print(f"🔍 Received request: {request.keyword}")

    # Step 1 — Scrape
    data = scrape_google_maps(request.keyword, request.max_results)
    raw_file = save_to_csv(data, request.keyword)

    # Step 2 — Clean
    df, cleaned_file = clean_data(raw_file)

    # Step 3 — Export
    excel_file = export_to_excel(cleaned_file)

    return ScrapeResponse(
        status="success",
        keyword=request.keyword,
        total_leads=len(df),
        hot_leads=len(df[df["Lead Status"] == "🔥 Hot Lead"]),
        has_website=len(df[df["Lead Status"] == "Has Website"]),
        excel_file=excel_file
    )

@router.get("/download/{keyword}")
def download_excel(keyword: str):
    """
    Downloads the Excel file for a given keyword
    """
    filename = keyword.replace(" ", "_")
    file_path = f"data/exports/{filename}_leads.xlsx"

    if not os.path.exists(file_path):
        return {"error": "File not found. Run /scrape first."}

    return FileResponse(
        path=file_path,
        filename=f"{filename}_leads.xlsx",
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )