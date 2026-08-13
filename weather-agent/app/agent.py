# ruff: noqa
# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import datetime
from zoneinfo import ZoneInfo

from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini
from google.genai import types


MODEL = "gemini-3.6-flash"


def get_weather(query: str) -> str:
    """Fetches weather information for a given city or location query.

    Args:
        query: A string containing the location to get weather information for.

    Returns:
        A string with weather information for the queried location.
    """
    loc = query.lower()
    weather_data = {
        "san francisco": "62°F (17°C), Partly Cloudy, Humidity: 75%, Wind: 12 mph NW",
        "sf": "62°F (17°C), Partly Cloudy, Humidity: 75%, Wind: 12 mph NW",
        "new york": "78°F (26°C), Clear Sky, Humidity: 55%, Wind: 8 mph E",
        "nyc": "78°F (26°C), Clear Sky, Humidity: 55%, Wind: 8 mph E",
        "london": "64°F (18°C), Light Rain, Humidity: 82%, Wind: 10 mph SW",
        "tokyo": "72°F (22°C), Sunny, Humidity: 60%, Wind: 5 mph E",
        "paris": "68°F (20°C), Mostly Sunny, Humidity: 65%, Wind: 7 mph N",
        "seattle": "58°F (14°C), Overcast, Humidity: 80%, Wind: 9 mph S",
    }
    for key, val in weather_data.items():
        if key in loc:
            return f"Weather for {query}: {val}"
    return f"Weather for {query}: 72°F (22°C), Sunny with a light breeze, Humidity: 50%."


def get_current_time(query: str) -> str:
    """Simulates getting the current time for a city.

    Args:
        query: The name of the city to get the current time for.

    Returns:
        A string with the current time information.
    """
    loc = query.lower()
    timezones = {
        "san francisco": "America/Los_Angeles",
        "sf": "America/Los_Angeles",
        "seattle": "America/Los_Angeles",
        "new york": "America/New_York",
        "nyc": "America/New_York",
        "london": "Europe/London",
        "paris": "Europe/Paris",
        "tokyo": "Asia/Tokyo",
    }
    tz_identifier = None
    for key, tz_name in timezones.items():
        if key in loc:
            tz_identifier = tz_name
            break

    if not tz_identifier:
        tz_identifier = "UTC"

    tz = ZoneInfo(tz_identifier)
    now = datetime.datetime.now(tz)
    return f"The current time in {query} is {now.strftime('%Y-%m-%d %H:%M:%S %Z')}"


root_agent = Agent(
    name="root_agent",
    model=Gemini(
        model=MODEL,
        retry_options=types.HttpRetryOptions(attempts=3),
    ),
    instruction="You are a friendly and knowledgeable Weather Assistant. Your goal is to provide accurate weather forecasts and local time information for requested cities using your weather and time tools. Always respond in a polite, concise, and helpful manner.",
    tools=[get_weather, get_current_time],
)

app = App(
    root_agent=root_agent,
    name="app",
)
