import os, datetime, random, webbrowser, platform, subprocess, math, re
import requests
from speech import speak   # your speak() lives in speech.py

# --- Helper for city extraction ---
def extract_city(user_text: str) -> str | None:
    """Capture multi-word city names after 'in '."""
    m = re.search(r"in\s+([a-zA-Z][a-zA-Z\s]+)", user_text.lower())
    if m:
        return m.group(1).strip().title()
    return None

# --- Main command handler ---
def handle_command(bus, text: str):
    t = text.lower().strip()

    # --- Weather handler ---
    if t == "open weather" or "weather" in t:
        try:
            loc = requests.get("http://ip-api.com/json/", timeout=4).json()
        except Exception:
            loc = {}

        city = extract_city(text) or loc.get("city", "Unknown")

        api_key = "c9abdecefb6a878e67729db35e364f5f"  # replace with valid OpenWeatherMap key
        url = "http://api.openweathermap.org/data/2.5/weather"
        params = {"q": city, "appid": api_key, "units": "metric"}

        try:
            data = requests.get(url, params=params, timeout=6).json()
        except Exception as e:
            msg = f"Sorry, I couldn’t get the weather: {str(e)}"
            bus.post("speak", msg)
            speak(msg)
            return None

        if "weather" in data and "main" in data:
            condition = data["weather"][0].get("description", "unknown").lower()
            temp = data["main"].get("temp")
            city_out = data.get("name", city)
            msg = f"Today in {city_out}, it is {condition} with {temp}°C."
        else:
            msg = f"Sorry, I couldn’t get the weather: {data.get('message', 'Unknown error')}"

        bus.post("speak", msg)
        speak(msg)
        return None

    # --- App / Site Handlers ---
    if text == "open gmail":
        webbrowser.open("https://mail.google.com")
        bus.post("speak", "Opening Gmail.")
        return True

    if text == "open youtube":
        webbrowser.open("https://www.youtube.com")
        bus.post("speak", "Opening YouTube.")
        return True

    if text == "open maps":
        webbrowser.open("https://www.google.com/maps")
        bus.post("speak", "Opening Google Maps.")
        return True

    if text == "open notepad":
        if platform.system() == "Windows":
            subprocess.Popen(["notepad"])
            bus.post("speak", "Opening Notepad.")
            return True


    if text == "open calculator":
        system = platform.system()
        if system == "Windows":
            subprocess.Popen(["calc"])
            bus.post("speak", "Opening Calculator.")
            return True
        elif system == "Darwin":  # macOS
            subprocess.Popen(["open", "-a", "Calculator"])
            bus.post("speak", "Opening Calculator.")
            return True
        elif system == "Linux":
            subprocess.Popen(["gnome-calculator"])
            bus.post("speak", "Opening Calculator.")
            return True

    # --- Utilities ---
    if text == "tell time":
        now = datetime.datetime.now().strftime("%H:%M")
        bus.post("speak", f"The time is {now}.")
        return True

    if text == "tell joke":
        jokes = [
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "Why was the computer cold? It left its Windows open!",
            "Why did the developer go broke? He used up all his cache!"
        ]
        bus.post("speak", random.choice(jokes))
        return True

    # --- Music Handlers ---
    if text == "play music":
        bus.post("speak", "Opening Spotify.")
        os.system("start spotify")
        return True

    # --- Arithmetic expressions ---
    if any(keyword in t for keyword in ["calculate", "compute", "solve", "evaluate", "math"]):
        expr = re.sub(r"(calculate|compute|solve|evaluate|do the math)", "", text).strip()
        try:
            allowed_names = {k: v for k, v in math.__dict__.items() if not k.startswith("__")}
            allowed_names.update({"pi": math.pi, "e": math.e, "math": math})
            result = eval(expr, {"__builtins__": {}}, allowed_names)
            bus.post("speak", f"The result is {result}")
        except Exception as e:
            bus.post("speak", f"Sorry, I couldn’t calculate that. Error: {e}")
        return True

    # --- Unit conversions (single, multi-word, compound) ---
    if any(keyword in t for keyword in ["convert", "change", "how many", "into", "to"]):
        match = re.search(r"(\d+(?:\.\d+)?)\s*([a-zA-Z°\s/]+)\s*(to|into|in)\s*([a-zA-Z°\s/]+)", t)
        if match:
            value, src, _, tgt = match.groups()
            value = float(value)

            # Normalize units
            unit_aliases = {
                # Time
                "sec": "second", "secs": "second", "second": "second", "seconds": "second",
                "min": "minute", "mins": "minute", "minute": "minute", "minutes": "minute",
                "hr": "hour", "hrs": "hour", "hour": "hour", "hours": "hour",
                "day": "day", "days": "day",
                "week": "week", "weeks": "week",
                "month": "month", "months": "month",
                "year": "year", "years": "year",

                # Length
                "m": "meter", "meter": "meter", "meters": "meter",
                "km": "kilometer", "kilometer": "kilometer", "kilometers": "kilometer",
                "cm": "centimeter", "centimeter": "centimeter", "centimeters": "centimeter",
                "inch": "inch", "inches": "inch",
                "ft": "foot", "foot": "foot", "feet": "foot",
                "mile": "mile", "miles": "mile",
                "nautical mile": "nautical mile", "nautical miles": "nautical mile",
                "square meter": "square meter", "square meters": "square meter",

                # Weight
                "g": "gram", "gram": "gram", "grams": "gram",
                "kg": "kilogram", "kilogram": "kilogram", "kilograms": "kilogram",
                "lb": "pound", "lbs": "pound", "pound": "pound", "pounds": "pound",

                # Volume
                "l": "liter", "liter": "liter", "liters": "liter",
                "ml": "milliliter", "milliliter": "milliliter", "milliliters": "milliliter",
                "gal": "gallon", "gallon": "gallon", "gallons": "gallon",
                "fluid ounce": "fluid ounce", "fluid ounces": "fluid ounce",

                # Data
                "kb": "kilobyte", "kilobyte": "kilobyte", "kilobytes": "kilobyte",
                "mb": "megabyte", "megabyte": "megabyte", "megabytes": "megabyte",
                "gb": "gigabyte", "gigabyte": "gigabyte", "gigabytes": "gigabyte",
                "tb": "terabyte", "terabyte": "terabyte", "terabytes": "terabyte",

                # Speed
                "km/h": "kilometer per hour", "kph": "kilometer per hour",
                "mph": "mile per hour", "mi/h": "mile per hour",
                "m/s": "meter per second",

                # Flow
                "l/s": "liter per second", "liters per second": "liter per second",
                "gpm": "gallon per minute", "gallons per minute": "gallon per minute",

                # Density
                "g/cm3": "gram per cubic centimeter", "grams per cubic centimeter": "gram per cubic centimeter",
                "kg/m3": "kilogram per cubic meter", "kilograms per cubic meter": "kilogram per cubic meter",

                # Temperature
                "c": "celsius", "°c": "celsius", "celsius": "celsius",
                "f": "fahrenheit", "°f": "fahrenheit", "fahrenheit": "fahrenheit",
            }

            src = unit_aliases.get(src.strip().lower(), src.strip().lower())
            tgt = unit_aliases.get

            unit_map = {
                # Time
                "second": 1,
                "minute": 60,
                "hour": 3600,
                "day": 86400,
                "week": 604800,
                "month": 2592000,
                "year": 31536000,

                # Length
                "meter": 1,
                "kilometer": 1000,
                "centimeter": 0.01,
                "inch": 0.0254,
                "foot": 0.3048,
                "mile": 1609.34,
                "nautical mile": 1852,
                "square meter": 1,  # base unit for area

                # Weight
                "gram": 0.001,
                "kilogram": 1,
                "pound": 0.453592,

                # Volume
                "liter": 1,
                "milliliter": 0.001,
                "gallon": 3.78541,
                "fluid ounce": 0.0295735,

                # Data
                "byte": 1,
                "kilobyte": 1024,
                "megabyte": 1024**2,
                "gigabyte": 1024**3,
                "terabyte": 1024**4,

                # Speed
                "meter per second": 1,
                "kilometer per hour": 1000/3600,   # 0.27778 m/s
                "mile per hour": 1609.34/3600,     # 0.44704 m/s

                # Flow
                "liter per second": 1,
                "gallon per minute": 3.78541/60,   # 0.06309 L/s

                # Density
                "gram per cubic centimeter": 1000, # 1000 kg/m3
                "kilogram per cubic meter": 1,
            }

            # Temperature special case
            if src == "celsius" and tgt == "fahrenheit":
                result = (value * 9/5) + 32
                bus.post("speak", f"{value}°C equals {result:.2f}°F")
                return True
            if src == "fahrenheit" and tgt == "celsius":
                result = (value - 32) * 5/9
                bus.post("speak", f"{value}°F equals {result:.2f}°C")
                return True

            # Generic conversion
            if src in unit_map and tgt in unit_map:
                base_value = value * unit_map[src]
                result = base_value / unit_map[tgt]
                bus.post("speak", f"{value} {src}(s) equals {result:.2f} {tgt}(s)")
                return True

    return None
