# Lead Generation Automation Tool

A web-based tool that searches Google Maps for local businesses, qualifies them as potential leads, and exports the results into a formatted Excel file — ready for your sales team.

---

## How It Works

You enter a keyword like `salons Indore` or `cafes Bhopal` through the web interface. The tool searches Google Maps, collects business details, identifies businesses without a website as hot leads, and delivers a color-coded Excel file.

---

## Features

- Search any business type in any city
- Collects business name, phone number, address, rating, category, and website
- Automatically tags businesses with no website as hot leads
- Exports a formatted Excel file with color-coded rows
- Simple web interface — no command line needed after setup

---

## Tech Stack

| Layer | Technology |
|---|---|
| Scraper | Python, Playwright |
| Data Processing | Pandas, openpyxl |
| Backend API | FastAPI, Uvicorn |
| Frontend | React, Vite, Tailwind CSS |

---

## Requirements

Make sure the following are installed on your machine before proceeding:

- [Python 3.10+](https://www.python.org/downloads/) — check "Add Python to PATH" during installation
- [Node.js 18+](https://nodejs.org/)
- [Git](https://git-scm.com/downloads)

---

## Setup

### 1. Clone the Repository

```bash
git clone https://github.com/choudhary09srishti-boop/Lead-gen-automation.git
cd Lead-gen-automation
```

### 2. Set Up Python Environment

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
playwright install chromium
```

### 3. Set Up Frontend

```bash
cd frontend
npm install
cd ..
```

---

## Running the Application

The application requires two terminals running simultaneously.

**Terminal 1 — Backend**

```bash
venv\Scripts\activate
uvicorn backend.main:app --reload
```

The API will be available at `http://127.0.0.1:8000`

**Terminal 2 — Frontend**

```bash
cd frontend
npm run dev
```

The web interface will be available at `http://localhost:5173`

---

## Usage

1. Open `http://localhost:5173` in your browser
2. Enter a keyword in the format `business type city` — for example `salons Raipur`
3. Select the number of results using the slider
4. Click **Generate Leads**
5. Wait while the tool searches Google Maps (approximately 1-2 minutes)
6. View the summary — total leads, hot leads, and businesses with websites
7. Click **Download Excel File**

---

## Understanding the Excel Output

The exported file is saved to `data/exports/` and contains the following columns:

| Column | Description |
|---|---|
| Name | Business name |
| Category | Type of business |
| Rating | Google Maps rating |
| Phone | Contact number |
| Address | Full address |
| Website | Website URL or "No Website" |
| Lead Status | Hot Lead or Has Website |
| Keyword | Search term used |

**Red rows** — No website. These are your primary leads.

**Green rows** — Already have a website.

---

## Project Structure

```
Lead-gen-automation/
│
├── backend/                  
│   ├── main.py               # FastAPI app entry point
│   └── routes.py             # API endpoints
│
├── scraper/                  
│   └── google_maps_scraper.py  # Playwright scraper
│
├── processing/               
│   ├── clean_data.py         # Data cleaning and lead qualification
│   └── export_excel.py       # Excel formatting and export
│
├── data/
│   ├── raw/                  # Raw scraped CSV files
│   ├── cleaned/              # Cleaned CSV files
│   └── exports/              # Final Excel files
│
├── frontend/                 # React web interface
├── requirements.txt          # Python dependencies
└── main.py                   # CLI pipeline runner
```

---

## API Reference

The backend exposes two endpoints:

**POST /scrape**

Accepts a keyword and max results, runs the full pipeline, and returns a summary.

```json
{
  "keyword": "salons Raipur",
  "max_results": 10
}
```

**GET /download/{keyword}**

Downloads the generated Excel file for the given keyword.

Interactive API documentation is available at `http://127.0.0.1:8000/docs`

---

## Troubleshooting

**Activation not working on Windows**

```bash
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**Browser closes too quickly**

Open `scraper/google_maps_scraper.py` and increase the sleep values from `8` to `12`.

**Frontend cannot connect to API**

Ensure Terminal 1 is running and uvicorn shows `Application startup complete` before using the interface.

**Excel file is empty**

Google Maps may have shown a captcha during scraping. Re-run the search. If a captcha appears in the browser window, complete it manually.

---

## License

This project is for internal use.
