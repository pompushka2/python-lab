import requests
import json
from bs4 import BeautifulSoup

url = "https://hubl.by/minsk/koncerty"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers, timeout=15)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

# Находим все блоки JSON-LD
scripts = soup.find_all(
    "script",
    type="application/ld+json"
)

events = []

for script in scripts:
    data = json.loads(script.string or script.get_text())

    # Ищем каталог мероприятий
    if data.get("@type") == "CollectionPage":

        items = data.get("mainEntity", {}).get(
            "itemListElement", []
        )

        for element in items:
            event = element.get("item", {})

            events.append({
                "Название": event.get("name"),
                "Дата и время": event.get("startDate"),
                "Площадка": event.get("location", {}).get("name"),
                "Цена от": event.get("offers", {}).get("lowPrice"),
                "Цена до": event.get("offers", {}).get("highPrice"),
                "Валюта": event.get("offers", {}).get("priceCurrency"),
                "Описание": event.get("description"),
                "Ссылка": event.get("url")
            })

print("Найдено мероприятий:", len(events))

for event in events[:5]:
    print("\n")
    for key, value in event.items():
        print(f"{key}: {value}")