from bs4 import BeautifulSoup
import datetime
import re

def extract_number(text):
    m = re.search(r'\d+', text)
    return int(m.group()) if m else 0

def parse_property(html, url):
    """
    Extract detailed information of a property from HTML.
    """
    soup = BeautifulSoup(html, "html.parser")

    # Title & Location
    title = soup.find("h1", class_="aea614fd").text.strip()
    location = soup.find("div", class_="cd230541").text.strip()

    # Info section
    more_info = soup.find_all("span", class_="_2fdf7fc5")
    property_type = price = bathrooms = area = purpose = bedrooms = None
    time_text = ""

    for tag in more_info:
        label = tag.get("aria-label")
        if label == "Type": property_type = tag.text.strip()
        elif label == "Price": price = tag.text.replace("PKR", "").strip()
        elif label == "Baths": bathrooms = tag.text.strip()
        elif label == "Area": area = tag.text.strip()
        elif label == "Purpose": purpose = tag.text.strip()
        elif label == "Beds": bedrooms = tag.text.strip()
        elif label == "Creation date": time_text = tag.text.strip()

    # Post date calculation
    today = datetime.datetime.today()
    if 'minute' or 'minutes' in time_text:
        date_posted = today.strftime('%Y-%m-%d')
    elif 'hour' or 'hours' in time_text:
        date_posted = today.strftime('%Y-%m-%d')
    elif 'day' in time_text:
        days = int(''.join(filter(str.isdigit, time_text)))
        date_posted = (today - datetime.timedelta(days=days)).strftime('%Y-%m-%d')
    elif 'month' in time_text:
        months = int(''.join(filter(str.isdigit, time_text)))
        date_posted = (today - datetime.timedelta(days=months*30)).strftime('%Y-%m-%d')
    elif 'year' in time_text:
        years = int(''.join(filter(str.isdigit, time_text)))
        date_posted = (today - datetime.timedelta(days=years*365)).strftime('%Y-%m-%d')
    else:
        date_posted = None

    # Features
    features = soup.find_all('span', class_='_9121cbf9')
    feature_texts = [f.text.strip() for f in features]

    built_year = extract_number(next((f for f in feature_texts if "Built in year" in f), ""))
    kitchens = extract_number(next((f for f in feature_texts if "Kitchens" in f), ""))
    store_rooms = extract_number(next((f for f in feature_texts if "Store Rooms" in f), ""))
    servant_quarters = extract_number(next((f for f in feature_texts if "Servant Quarters" in f), ""))

    # Boolean features
    furnished = 'Furnished' in feature_texts
    gym = 'Gym' in feature_texts
    study_room = 'Study Room' in feature_texts
    drawing_room = 'Drawing Room' in feature_texts
    dining_room = 'Dining Room' in feature_texts
    electricity_backup = 'Electricity Backup' in feature_texts
    swimming_pool = 'Swimming Pool' in feature_texts
    lawn_garden = 'Lawn or Garden' in feature_texts
    lounge = 'Lounge or Sitting Room' in feature_texts

    return {
        "Title": title,
        "Location": location,
        "Type": property_type,
        "Price": price,
        "Area": area,
        "Bedrooms": bedrooms,
        "Bathrooms": bathrooms,
        "Purpose": purpose,
        "Date Posted": date_posted,
        "Built Year": built_year,
        "Kitchens": kitchens,
        "Store Rooms": store_rooms,
        "Servant Quarters": servant_quarters,
        "Furnished": furnished,
        "Gym": gym,
        "Study Room": study_room,
        "Drawing Room": drawing_room,
        "Dining Room": dining_room,
        "Lawn/Garden": lawn_garden,
        "Swimming Pool": swimming_pool,
        "Electricity Backup": electricity_backup,
        "Lounge/Sitting Room": lounge,
        "Link": url
    }
