import pandas as pd
from scraper.fetch import fetch
from scraper.property_page import parse_property

def scrape_batch(urls, output_file):
    all_properties = []
    for i, url in enumerate(urls, 1):
        try:
            print(f"Scraping property {i}/{len(urls)}")
            html = fetch(url)
            prop_data = parse_property(html, url)
            all_properties.append(prop_data)
        except Exception as e:
            print(f"Error scraping {url}: {e}")
            continue

    # Save CSV
    pd.DataFrame(all_properties).to_csv(output_file, index=False, encoding='utf-8-sig')
    print(f"✅ Batch scraping complete. Saved to {output_file}")
