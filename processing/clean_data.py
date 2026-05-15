import pandas as pd
import os

def clean_data(input_file: str):
    """
    Cleans raw scraped data and qualifies leads.
    """
    
    print(f"📂 Loading: {input_file}")
    df = pd.read_csv(input_file)

    # ── 1. Strip \n and extra spaces ──────────────────────
    df["Address"] = df["Address"].str.replace("\n", "").str.strip()
    df["Phone"] = df["Phone"].str.replace("\n", "").str.strip()
    df["Name"] = df["Name"].str.strip()

    # ── 2. Fix Rating — extract just the number ───────────
    df["Rating"] = df["Rating"].str.extract(r"(\d+\.\d+)")

    # ── 3. Lead Qualification ─────────────────────────────
    df["Website"] = df["Website"].fillna("No Website")
    df["Lead Status"] = df["Website"].apply(
        lambda x: "🔥 Hot Lead" if x == "No Website" else "Has Website"
    )

    # ── 4. Remove duplicates ──────────────────────────────
    df = df.drop_duplicates(subset=["Name", "Phone"])

    # ── 5. Reorder columns ────────────────────────────────
    df = df[["Name", "Category", "Rating", "Phone", 
             "Address", "Website", "Lead Status", "Keyword"]]

    # ── 6. Save cleaned data ──────────────────────────────
    os.makedirs("data/cleaned", exist_ok=True)
    keyword = input_file.split("/")[-1].replace(".csv", "")
    output_file = f"data/cleaned/{keyword}_cleaned.csv"
    df.to_csv(output_file, index=False)
    
    print(f"✅ Cleaned {len(df)} records")
    print(f"🔥 Hot Leads: {len(df[df['Lead Status'] == '🔥 Hot Lead'])}")
    print(f"🌐 Has Website: {len(df[df['Lead Status'] == 'Has Website'])}")
    print(f"💾 Saved to: {output_file}")
    
    return df, output_file


if __name__ == "__main__":
    df, output_file = clean_data("data/raw/salons_Indore.csv")
    print("\n📊 Preview:")
    print(df.to_string())