import pandas as pd
from scraper.listing_links import collect_links

def save_links(start_page, end_page, output_file):
    links = collect_links(start_page, end_page)
    pd.DataFrame({"link": links}).to_csv(output_file, index=False, encoding='utf-8-sig')
    print(f"✅ Links saved to {output_file}")
