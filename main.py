import pandas as pd
from pipelines.collect_links import save_links
from pipelines.scrape_properties import scrape_batch
from apify import Actor

async def main():
    # Step 1: Get input parameters from Apify
    input_data = await Actor.get_input()  # Get input parameters (start_page, end_page)
    start_page = input_data.get('start_page', 1)  # Default to 1 if not provided
    end_page = input_data.get('end_page', 1)    # Default to 10 if not provided

    # Step 2: Collect all property links (scrape links for given pages)
    output_links_path = "data/links/lahore_links.csv"
    save_links(start_page, end_page, output_links_path)

    # Step 3: Read the saved links from the CSV
    df = pd.read_csv(output_links_path)
    urls = df['link'].tolist()

    # Step 4: Scrape properties in batches and save them in the output folder
    output_properties_path = "data/output/properties.csv"
    scrape_batch(urls, output_properties_path)

    # Step 5: Optionally push data or log the success to Apify
    await Actor.push_data({"status": "scraping complete", "start_page": start_page, "end_page": end_page})


