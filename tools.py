import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("COUNTRY_API_KEY")


def country_info(country):
    try:
        url = "https://api.api-ninjas.com/v1/country"

        headers = {
            "X-Api-Key": API_KEY
        }

        response = requests.get(
            url,
            headers=headers,
            params={"name": country},
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        if not data:
            return {"error": "Country not found"}

        c = data[0]

        population = c.get("population", 0)
        if population:
            population = int(population * 1000)

        currency = c.get("currency", {})

        return {
            "Country": c.get("name"),
            "Capital": c.get("capital"),
            "Region": c.get("region"),
            "Population": population,
            "Currency": f"{currency.get('code')} ({currency.get('name')})",
            "ISO2": c.get("iso2")
        }

    except Exception as e:
        return {"error": str(e)}