from pipelines.collect_links import save_links
from pipelines.scrape_properties import scrape_batch

# Step 1: Collect all property links (example: pages 1-10)
save_links(1, 1, "data/links/lahore_links.csv")

# Step 2: Read saved links
import pandas as pd
df = pd.read_csv("data/links/lahore_links.csv")
urls = df['link'].tolist()

# Step 3: Scrape properties in batches
scrape_batch(urls, "data/output/properties.csv")
