import time
import pandas as pd
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

def setup_driver():
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    return driver

def fetch_crypto_data():
    driver = setup_driver()
    driver.get("https://coinmarketcap.com/")
    time.sleep(5)

    # ✅ Only Top 10
    rows = driver.find_elements(By.XPATH, "//tbody/tr")[:10]

    data = []
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    for rank, row in enumerate(rows, start=1):
        cols = row.find_elements(By.TAG_NAME, "td")

        name = cols[2].find_element(By.TAG_NAME, "p").text
        symbol = cols[2].find_elements(By.TAG_NAME, "p")[1].text
        price = cols[3].text
        change_24h = cols[4].text
        market_cap = cols[7].text

        data.append({
            "Rank": rank,
            "Name": name,
            "Symbol": symbol,
            "Price": price,
            "24h_Change": change_24h,
            "Market_Cap": market_cap,
            "Timestamp": timestamp
        })

    driver.quit()
    return data

def save_to_csv(data, filename="crypto_prices_selenium.csv"):
    df = pd.DataFrame(data)

    try:
        existing = pd.read_csv(filename)
        updated = pd.concat([existing, df], ignore_index=True)
        updated.to_csv(filename, index=False)
        print("\n✅ Data appended to", filename)
    except FileNotFoundError:
        df.to_csv(filename, index=False)
        print("\n✅ New file created:", filename)

def display_data(data):
    print("\n================ TOP 10 CRYPTOCURRENCIES ================\n")
    print(f"{'Rank':<4} {'Name':<15} {'Symbol':<7} {'Price':<15} {'24h Change':<12} {'Market Cap'}")
    print("-"*80)

    for coin in data:
        print(f"{coin['Rank']:<4} {coin['Name']:<15} {coin['Symbol']:<7} {coin['Price']:<15} {coin['24h_Change']:<12} {coin['Market_Cap']}")
def main():
    print("Fetching Top 10 cryptocurrencies...")
    crypto_data = fetch_crypto_data()
    display_data(crypto_data)
    save_to_csv(crypto_data)

if __name__ == "__main__":
    main()