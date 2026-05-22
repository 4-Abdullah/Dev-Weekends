#!/usr/bin/env python3
import argparse
import requests
import time
import os
from rich import print
from rich.table import Table

API_URL = "http://api.weatherapi.com/v1/current.json"

def fetch_weather(city, api_key, retries=3):
    """Fetch weather data with retry and error handling."""
    print(f"[cyan]Fetching weather data for [bold]{city}[/bold]...[/cyan]")
    for attempt in range(retries):
        try:
            response = requests.get(API_URL, params={
                "key": api_key,
                "q": city,
                "aqi": "no"
            }, timeout=5)

            if response.status_code == 200:
                data = response.json()
                if "current" not in data:
                    print(f"[red]Error:[/red] Invalid data for {city}")
                    return None
                print(f"[green]✓ Success:[/green] Data received for {city}")
                return data

            elif response.status_code == 400:
                print(f"[yellow]Bad request:[/yellow] Check city name '{city}'")
                return None

            elif response.status_code == 401:
                print("[red]Error:[/red] Invalid API key. Please verify your key.")
                return None

            else:
                print(f"[red]API error:[/red] {response.status_code}")
        except requests.exceptions.Timeout:
            print(f"[yellow]Timeout:[/yellow] Retrying ({attempt+1}/{retries})...")
            time.sleep(2 ** attempt)
        except requests.exceptions.RequestException as e:
            print(f"[red]Network error:[/red] {e}")
            return None

    print(f"[red]Failed to fetch data for {city} after {retries} retries.[/red]")
    return None

def compare_weather(cities, api_key):
    """Compare weather across multiple cities."""
    results = []
    for city in cities:
        data = fetch_weather(city, api_key)
        if data:
            results.append(data)

    # ✅ Only show table if all cities succeeded
    if len(results) == len(cities):
        table = Table(title="🌤 Weather Comparison")
        table.add_column("City", style="cyan")
        table.add_column("Temp (°C)", style="magenta")
        table.add_column("Humidity (%)", style="green")
        table.add_column("Wind (kph)", style="blue")

        for data in results:
            current = data["current"]
            location = data["location"]
            table.add_row(
                location["name"],
                str(current["temp_c"]),
                str(current["humidity"]),
                str(current["wind_kph"])
            )
        print(table)
    else:
        print("[red]❌ Error:[/red] One or more city requests failed. Table not displayed.")

def main():
    parser = argparse.ArgumentParser(description="Compare weather between cities using WeatherAPI.com.")
    parser.add_argument("command", choices=["compare"], help="Command to run (compare)")
    parser.add_argument("cities", nargs="+", help="List of cities to compare")
    parser.add_argument("--key", help="Your WeatherAPI.com API key")
    args = parser.parse_args()

    api_key = args.key or os.getenv("WEATHERAPI_KEY")
    if not api_key:
        print("[red]Error:[/red] No API key provided. Use --key or set WEATHERAPI_KEY env var.")
        return

    if args.command == "compare":
        compare_weather(args.cities, api_key)

if __name__ == "__main__":
    main()
