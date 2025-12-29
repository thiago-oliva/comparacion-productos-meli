import sqlite3
import re
from datetime import datetime
from playwright.sync_api import sync_playwright
import pandas as pd

DB_NAME = "products.db"

# ---------- DB ----------
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        url TEXT UNIQUE,
        title TEXT,
        free_shipping BOOLEAN,
        sold TEXT,
        rating REAL,
        reviews INTEGER
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS price_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        product_url TEXT,
        price INTEGER,
        original_price INTEGER,
        discount INTEGER,
        scraped_at TEXT
    )
    """)

    conn.commit()
    conn.close()


# ---------- HELPERS ----------
def clean_number(text):
    if not text:
        return None
    digits = re.sub(r"\D", "", text)
    return int(digits) if digits else None


def has_discount(page):
    return page.locator("span.andes-money-amount__discount").count() > 0


def extract_prices(page, discount_exists):
    fractions = page.locator(
        "div.ui-pdp-price__main-container span.andes-money-amount__fraction"
    ).all_text_contents()

    prices = [clean_number(p) for p in fractions if clean_number(p)]

    if not prices:
        return None, None

    # 🔒 SIN DESCUENTO → precio = mayor
    if not discount_exists:
        return max(prices), None

    # 🔒 CON DESCUENTO → dos mayores
    prices = sorted(prices, reverse=True)
    original, price = prices[0], prices[1]

    if original > price:
        return price, original

    return max(prices), None


def calculate_discount(price, original):
    if not price or not original:
        return None
    d = round((original - price) / original * 100)
    return d if d > 0 else None


def get_text(page, selector):
    try:
        return page.locator(selector).first.text_content(timeout=2000).strip()
    except:
        return None


def has_free_shipping(page):
    return page.locator("span.ui-pdp-color--GREEN").count() > 0


# ---------- SCRAPER ----------
def scrape_product(page, url):
    page.goto(url, timeout=60000)
    page.wait_for_load_state("domcontentloaded")

    title = get_text(page, "h1")

    discount_exists = has_discount(page)
    price, original = extract_prices(page, discount_exists)
    discount = calculate_discount(price, original)

    free_shipping = has_free_shipping(page)
    sold = get_text(page, "span.ui-pdp-subtitle")

    rating = get_text(page, "span.ui-pdp-review__rating")
    rating = float(rating) if rating else None

    reviews = get_text(page, "span.ui-pdp-review__amount")
    reviews = clean_number(reviews)

    return {
        "url": url,
        "title": title,
        "price": price,
        "original": original,
        "discount": discount,
        "free_shipping": free_shipping,
        "sold": sold,
        "rating": rating,
        "reviews": reviews
    }


# ---------- SAVE ----------
def save_data(data):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("""
    INSERT OR IGNORE INTO products (url, title, free_shipping, sold, rating, reviews)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (
        data["url"],
        data["title"],
        data["free_shipping"],
        data["sold"],
        data["rating"],
        data["reviews"]
    ))

    cur.execute("""
    INSERT INTO price_history (product_url, price, original_price, discount, scraped_at)
    VALUES (?, ?, ?, ?, ?)
    """, (
        data["url"],
        data["price"],
        data["original"],
        data["discount"],
        datetime.now().isoformat()
    ))

    conn.commit()
    conn.close()


# ---------- EXPORT CSV ----------
def export_csv():
    conn = sqlite3.connect(DB_NAME)

    df_products = pd.read_sql("SELECT * FROM products", conn)
    df_prices = pd.read_sql("SELECT * FROM price_history", conn)

    conn.close()

    df_products.to_csv("products.csv", index=False)
    df_prices.to_csv("price_history.csv", index=False)

    print("📤 CSVs actualizados para Power BI")


# ---------- MAIN ----------
def main():
    init_db()

    with open("products.txt", "r", encoding="utf-8") as f:
        urls = [l.strip() for l in f if l.strip()]

    print(f"\n🔎 Procesando {len(urls)} productos\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            slow_mo=200
        )

        context = browser.new_context(
            locale="es-AR",
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/122.0.0.0 Safari/537.36"
            )
        )

        page = context.new_page()

        for url in urls:
            try:
                data = scrape_product(page, url)
                save_data(data)

                print(f"✅ {data['title']}")
                print(f"   Precio: ${data['price']}")
                print(f"   Original: ${data['original']}")
                print(f"   Descuento: {data['discount']}")
                print(f"   Envío gratis: {data['free_shipping']}")
                print(f"   Vendidos: {data['sold']}")
                print(f"   Rating: {data['rating']} ({data['reviews']})\n")

            except Exception as e:
                print(f"❌ Error cargando: {url}")
                print(e, "\n")

        browser.close()

    export_csv()
    print("✔ Proceso finalizado")


if __name__ == "__main__":
    main()
