# ruff: noqa
# Copyright 2026 Google LLC

import datetime
from typing import Dict, List, Optional
from zoneinfo import ZoneInfo

from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini
from google.genai import types

MODEL = "gemini-3.6-flash"

# Simulated database of California State Parks campsites with official state park page IDs
CAMPSITE_DATABASE = [
    {
        "park_id": "pfeiffer-big-sur",
        "official_page_id": 578,
        "park_name": "Pfeiffer Big Sur State Park",
        "region": "Central Coast / Big Sur",
        "site_number": "Site 42 (South Grove)",
        "site_type": "Tent / Small Camper",
        "nightly_rate": 35.0,
        "max_capacity": 6,
        "max_vehicle_length_ft": 24,
        "dog_friendly": True,
        "hookups": False,
        "shade": "Full (Redwoods)",
        "available_dates": ["2026-08-15", "2026-08-16", "2026-08-17", "2026-08-18", "2026-08-20", "2026-09-01", "2026-09-02", "2026-09-10", "2026-09-11", "2026-09-12", "2026-09-13", "2026-09-14"],
        "reserve_url": "https://www.reservecalifornia.com/",
        "description": "Nestled among giant coast redwoods along the Big Sur River. Fire ring, picnic table, and food locker provided."
    },
    {
        "park_id": "pfeiffer-big-sur",
        "official_page_id": 578,
        "park_name": "Pfeiffer Big Sur State Park",
        "region": "Central Coast / Big Sur",
        "site_number": "Site 108 (Weyland)",
        "site_type": "RV / Trailer / Tent",
        "nightly_rate": 50.0,
        "max_capacity": 8,
        "max_vehicle_length_ft": 32,
        "dog_friendly": True,
        "hookups": True,
        "shade": "Partial",
        "available_dates": ["2026-08-16", "2026-08-17", "2026-08-25", "2026-09-10", "2026-09-11", "2026-09-12", "2026-09-13", "2026-09-14"],
        "reserve_url": "https://www.reservecalifornia.com/",
        "description": "Spacious back-in RV site with electrical hookups and river access nearby."
    },
    {
        "park_id": "dl-bliss",
        "official_page_id": 505,
        "park_name": "D.L. Bliss State Park",
        "region": "High Sierra / Lake Tahoe",
        "site_number": "Site 18 (Calawee Cove)",
        "site_type": "Tent Only",
        "nightly_rate": 45.0,
        "max_capacity": 6,
        "max_vehicle_length_ft": 20,
        "dog_friendly": False,
        "hookups": False,
        "shade": "Moderate (Ponderosa Pine)",
        "available_dates": ["2026-08-18", "2026-08-19", "2026-08-20", "2026-09-05", "2026-09-06", "2026-09-07"],
        "reserve_url": "https://www.reservecalifornia.com/",
        "description": "Short walk to crystal-clear Rubicon Trail waters and granite lake overlooks."
    },
    {
        "park_id": "big-basin",
        "official_page_id": 540,
        "park_name": "Big Basin Redwoods State Park",
        "region": "Santa Cruz Mountains",
        "site_number": "Site 12 (Bloom's Creek)",
        "site_type": "Tent / Camper Van",
        "nightly_rate": 35.0,
        "max_capacity": 6,
        "max_vehicle_length_ft": 22,
        "dog_friendly": True,
        "hookups": False,
        "shade": "Full Redwoods",
        "available_dates": ["2026-08-15", "2026-08-16", "2026-08-17", "2026-08-18", "2026-08-19", "2026-09-01", "2026-09-02", "2026-09-03"],
        "reserve_url": "https://www.reservecalifornia.com/",
        "description": "Historic redwood grove site near hiking trails and visitor station."
    },
    {
        "park_id": "carpinteria",
        "official_page_id": 599,
        "park_name": "Carpinteria State Beach",
        "region": "Southern Coast / Santa Barbara",
        "site_number": "Site 85 (Anacapa Loop)",
        "site_type": "Full Hookup RV",
        "nightly_rate": 60.0,
        "max_capacity": 8,
        "max_vehicle_length_ft": 35,
        "dog_friendly": True,
        "hookups": True,
        "shade": "Open Coastal",
        "available_dates": ["2026-08-15", "2026-08-16", "2026-08-22", "2026-08-23", "2026-09-15", "2026-09-16"],
        "reserve_url": "https://www.reservecalifornia.com/",
        "description": "Steps from the beach, voted world's safest beach for swimming. Water, sewer, and power included."
    },
    {
        "park_id": "mcarthur-burney",
        "official_page_id": 455,
        "park_name": "McArthur-Burney Falls Memorial State Park",
        "region": "Shasta / Cascade",
        "site_number": "Site 34 (Pioneer Loop)",
        "site_type": "Tent / RV",
        "nightly_rate": 35.0,
        "max_capacity": 6,
        "max_vehicle_length_ft": 30,
        "dog_friendly": True,
        "hookups": False,
        "shade": "Heavy Pine/Fir",
        "available_dates": ["2026-08-15", "2026-08-16", "2026-08-17", "2026-08-18", "2026-09-01", "2026-09-02"],
        "reserve_url": "https://www.reservecalifornia.com/",
        "description": "Near the magnificent 129-foot Burney Falls waterfall and Lake Britton boat launch."
    }
]


import math

# Approximate coordinates (latitude, longitude) for California State Parks
PARK_COORDINATES = {
    "Pfeiffer Big Sur State Park": (36.2514, -121.7828),
    "Andrew Molera State Park": (36.2872, -121.8447),
    "Julia Pfeiffer Burns State Park": (36.1593, -121.6706),
    "Big Basin Redwoods State Park": (37.1725, -122.2228),
    "Henry Cowell Redwoods State Park": (37.0423, -122.0620),
    "Natural Bridges State Beach": (36.9535, -122.0570),
    "New Brighton State Beach": (36.9802, -121.9304),
    "Half Moon Bay State Beach": (37.4616, -122.4439),
    "Mount Tamalpais State Park": (37.9235, -122.5965),
    "Angel Island State Park": (37.8609, -122.4326),
    "China Camp State Park": (38.0016, -122.4647),
    "Samuel P. Taylor State Park": (38.0242, -122.7303),
    "Bothe-Napa Valley State Park": (38.5521, -122.5258),
    "D.L. Bliss State Park": (38.9983, -120.1006),
    "Emerald Bay State Park": (38.9547, -120.1030),
    "Ed Z'berg Sugar Pine Point State Park": (39.0531, -120.1186),
    "Donner Memorial State Park": (39.3175, -120.2356),
    "Calaveras Big Trees State Park": (38.2788, -120.3082),
    "Carpinteria State Beach": (34.3905, -119.5204),
    "El Capitán State Beach": (34.4608, -120.0247),
    "Refugio State Beach": (34.4647, -120.0700),
    "Gaviota State Beach": (34.4716, -120.2281),
    "McArthur-Burney Falls Memorial State Park": (41.0118, -121.6517),
    "Castle Crags State Park": (41.1557, -122.3275),
    "Humboldt Redwoods State Park": (40.3208, -123.9161),
    "Prairie Creek Redwoods State Park": (41.3853, -124.0205),
    "Jedediah Smith Redwoods State Park": (41.7963, -124.0847),
    "Anza-Borrego Desert State Park": (33.2568, -116.4053),
    "Cuyamaca Rancho State Park": (32.9554, -116.5828),
    "Crystal Cove State Park": (33.5744, -117.8406),
    "Leo Carrillo State Park": (34.0450, -118.9328),
    "Malibu Creek State Park": (34.0984, -118.7308),
    "Point Mugu State Park": (34.0883, -119.0117),
    "Año Nuevo State Park": (37.1183, -122.3323),
    "Pismo State Beach": (35.1292, -120.6272),
    "Morro Bay State Park": (35.3475, -120.8350),
    "Montaña de Oro State Park": (35.2721, -120.8872),
    "Hearst San Simeon State Park": (35.6385, -121.1444),
}

# Major California cities & origin coordinates
CITY_COORDINATES = {
    "san francisco": (37.7749, -122.4194),
    "sf": (37.7749, -122.4194),
    "san jose": (37.3382, -121.8863),
    "oakland": (37.8044, -122.2711),
    "berkeley": (37.8715, -122.2730),
    "santa cruz": (36.9741, -122.0308),
    "monterey": (36.6002, -121.8947),
    "sacramento": (38.5816, -121.4944),
    "lake tahoe": (38.9399, -119.9772),
    "tahoe": (38.9399, -119.9772),
    "truckee": (39.3280, -120.1833),
    "los angeles": (34.0522, -118.2437),
    "la": (34.0522, -118.2437),
    "santa barbara": (34.4208, -119.6982),
    "san diego": (32.7157, -117.1611),
    "fresno": (36.7468, -119.7726),
    "bakersfield": (35.3733, -119.0187),
    "redding": (40.5865, -122.3917),
    "eureka": (40.8021, -124.1637),
    "napa": (38.2975, -122.2869),
    "santa rosa": (38.4404, -122.7141),
    "san luis obispo": (35.2828, -120.6596),
    "palm springs": (33.8303, -116.5453),
}


def haversine_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Calculates distance in miles between two latitude/longitude points."""
    R = 3958.8  # Earth radius in miles
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(math.radians(lat1))
        * math.cos(math.radians(lat2))
        * math.sin(dlon / 2) ** 2
    )
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c


def find_parks_near_location(
    user_address_or_city: str,
    radius_miles: float = 50.0,
) -> Dict:
    """Finds California State Parks within a given radius (in miles) of a city or address.

    Args:
        user_address_or_city: User's starting city or location (e.g. 'San Francisco', 'San Jose', 'Sacramento', 'Santa Cruz', 'Los Angeles').
        radius_miles: Search radius in miles (e.g. 25, 50, 100). Default is 50 miles.

    Returns:
        Dict containing nearby parks sorted by distance, with distance in miles and campsite availability overview.
    """
    clean_location = user_address_or_city.lower().strip()
    origin_coords = None

    # Exact or fuzzy match city
    for city, coords in CITY_COORDINATES.items():
        if city in clean_location:
            origin_coords = coords
            break

    if not origin_coords:
        # Default fallback to San Francisco / Bay Area center if unknown city
        origin_coords = (37.7749, -122.4194)

    results = []
    lat1, lon1 = origin_coords

    for park_name, (lat2, lon2) in PARK_COORDINATES.items():
        dist = haversine_distance(lat1, lon1, lat2, lon2)
        if dist <= radius_miles:
            # Check if we have campsite inventory for this park
            has_inventory = any(
                p["park_name"].lower() in park_name.lower() or park_name.lower() in p["park_name"].lower()
                for p in CAMPSITE_DATABASE
            )
            results.append({
                "park_name": park_name,
                "distance_miles": round(dist, 1),
                "campsite_inventory_available": "Yes ⛺" if has_inventory else "Park info available 🌲",
            })

    results.sort(key=lambda x: x["distance_miles"])

    return {
        "origin_location": user_address_or_city.title(),
        "search_radius_miles": radius_miles,
        "user_preference_note": f"User location: {user_address_or_city.title()}, preferred driving radius: {radius_miles} miles.",
        "parks_found_count": len(results),
        "nearby_parks": results if results else f"No state parks found within {radius_miles} miles of {user_address_or_city}. Try increasing your radius (e.g., 75 or 100 miles)."
    }


def search_campsites(
    location_or_park: str,
    check_in_date: Optional[str] = None,
    check_out_date: Optional[str] = None,
    dog_friendly: Optional[bool] = None,
    max_price_per_night: Optional[float] = None,
    needs_hookups: Optional[bool] = None,
) -> Dict:
    """Searches for available campsites in California State Parks based on criteria.

    Args:
        location_or_park: Park name or region (e.g. 'Big Sur', 'Tahoe', 'Santa Cruz', 'Coastal', 'Pfeiffer').
        check_in_date: Check-in date in YYYY-MM-DD format.
        check_out_date: Check-out date in YYYY-MM-DD format.
        dog_friendly: Set True if bringing a dog/pet.
        max_price_per_night: Maximum nightly budget in USD.
        needs_hookups: Set True if electrical/water hookups are required for RV.

    Returns:
        Dict containing search results and matching campsite listings.
    """
    query = location_or_park.lower()
    matches = []

    for site in CAMPSITE_DATABASE:
        # Match location/park
        park_match = (
            query in site["park_name"].lower()
            or query in site["region"].lower()
            or query in site["park_id"].lower()
            or ("big sur" in query and "big sur" in site["region"].lower())
            or ("tahoe" in query and "tahoe" in site["region"].lower())
            or ("santa cruz" in query and "santa cruz" in site["region"].lower())
            or ("shasta" in query and "shasta" in site["region"].lower())
            or ("coastal" in query and "coast" in site["region"].lower())
            or ("all" in query or "california" in query)
        )
        if not park_match:
            continue

        # Filter dog friendly
        if dog_friendly is True and not site["dog_friendly"]:
            continue

        # Filter price
        if max_price_per_night is not None and site["nightly_rate"] > max_price_per_night:
            continue

        # Filter hookups
        if needs_hookups is True and not site["hookups"]:
            continue

        # Check date availability if dates supplied
        date_available = True
        if check_in_date:
            if check_in_date not in site["available_dates"]:
                date_available = False

        matches.append({
            "park": site["park_name"],
            "region": site["region"],
            "site": site["site_number"],
            "type": site["site_type"],
            "nightly_rate": f"${site['nightly_rate']:.2f}",
            "max_capacity": site["max_capacity"],
            "dog_friendly": "Yes 🐕" if site["dog_friendly"] else "No 🚫",
            "hookups": "Yes ⚡" if site["hookups"] else "No 🏕️",
            "shade": site["shade"],
            "available_date_match": date_available,
            "description": site["description"],
        })

    return {
        "search_query": location_or_park,
        "dog_friendly_filter_applied": dog_friendly,
        "user_preference_note": "User requested dog-friendly campsites." if dog_friendly is True else "User dog-friendly preference noted.",
        "results_found": len(matches),
        "campsites": matches if matches else "No exact campsite matches found. Try broadening the date range or price threshold."
    }


def get_park_info(park_name_or_id: str) -> Dict:
    """Retrieves official information, rules, and highlights for a California State Park.

    Args:
        park_name_or_id: Name or ID of the park (e.g. 'Pfeiffer Big Sur', 'D.L. Bliss', 'Big Basin').

    Returns:
        Dict with park rules, dog policy, vehicle limits, and highlights.
    """
    query = park_name_or_id.lower()
    
    if "big sur" in query or "pfeiffer" in query:
        return {
            "park_name": "Pfeiffer Big Sur State Park",
            "county": "Monterey County",
            "highlights": "Giant Redwood groves, Big Sur River, Redwood Deck, Buzzards Roost Trail.",
            "dog_policy": "Dogs allowed on paved roads, picnic areas, and campgrounds. NOT allowed on dirt hiking trails.",
            "vehicle_limit": "Max 2 vehicles per campsite. RV max length 32 ft.",
            "quiet_hours": "10:00 PM to 6:00 AM.",
            "reservation_window": "6 months rolling in advance on ReserveCalifornia."
        }
    elif "bliss" in query or "tahoe" in query:
        return {
            "park_name": "D.L. Bliss State Park",
            "county": "El Dorado County (Lake Tahoe)",
            "highlights": "Rubicon Point, Calawee Cove Beach, Balancing Rock Trail, Lake Tahoe views.",
            "dog_policy": "Dogs permitted on leash in campsite and paved areas. NOT permitted on beaches or Rubicon Trail.",
            "vehicle_limit": "Max 2 vehicles per site. RV max length 20-24 ft due to steep narrow access road.",
            "bear_safety": "MANDATORY food locker storage at all times. Black bears active in Tahoe basin.",
            "reservation_window": "6 months rolling in advance on ReserveCalifornia."
        }
    elif "basin" in query or "santa cruz" in query:
        return {
            "park_name": "Big Basin Redwoods State Park",
            "county": "Santa Cruz County",
            "highlights": "California's oldest State Park (est. 1902). Ancient Coast Redwoods, Berry Creek Falls.",
            "dog_policy": "Dogs allowed in paved parking and campsite areas on 6-ft leash.",
            "vehicle_limit": "Max 2 vehicles per site.",
            "reservation_window": "6 months rolling in advance on ReserveCalifornia."
        }
    else:
        return {
            "park_name": park_name_or_id.title(),
            "state_system": "California State Parks (Department of Parks and Recreation)",
            "dog_policy": "Dogs generally permitted on 6-foot leashes in campgrounds and paved areas; restricted on most dirt trails and sandy beaches.",
            "reservation_system": "ReserveCalifornia.com (rolling 6-month window opens at 8:00 AM PT).",
            "standard_fees": "$35-$60/night depending on location and hookups, plus $7.99 reservation fee."
        }


def calculate_trip_cost(
    nightly_rate: float,
    number_of_nights: int,
    number_of_vehicles: int = 1,
    extra_vehicle_fee_per_night: float = 10.0,
) -> Dict:
    """Calculates the total estimated cost for a California State Parks camping reservation.

    Args:
        nightly_rate: Base campsite fee per night in USD (e.g. 35.0, 50.0).
        number_of_nights: Number of nights reserved.
        number_of_vehicles: Total number of vehicles bringing (1 primary is included in site fee).
        extra_vehicle_fee_per_night: Fee per extra vehicle per night (default $10.00).

    Returns:
        Dict with itemized costs and grand total.
    """
    base_camping_total = nightly_rate * number_of_nights
    reservation_fee = 7.99  # Standard ReserveCalifornia transaction fee
    extra_vehicles = max(0, number_of_vehicles - 1)
    extra_vehicle_total = extra_vehicles * extra_vehicle_fee_per_night * number_of_nights
    grand_total = base_camping_total + reservation_fee + extra_vehicle_total

    return {
        "itemized_summary": {
            "nightly_rate": f"${nightly_rate:.2f}",
            "number_of_nights": number_of_nights,
            "subtotal_campsite": f"${base_camping_total:.2f}",
            "reserve_california_fee": f"${reservation_fee:.2f}",
            "extra_vehicles_count": extra_vehicles,
            "extra_vehicle_total_fee": f"${extra_vehicle_total:.2f}",
        },
        "grand_total_usd": f"${grand_total:.2f}",
        "note": "Prices do not include optional firewood ($10/bundle) or state park day-use entry for non-registered visitors."
    }


def get_weather_forecast(park_or_region: str) -> str:
    """Provides current and upcoming weather forecast for California State Park regions.

    Args:
        park_or_region: Name of park or region (e.g. 'Big Sur', 'Tahoe', 'Santa Cruz', 'Southern Coast').

    Returns:
        String summary of regional weather, temperatures, and packing advice.
    """
    query = park_or_region.lower()
    if "big sur" in query or "pfeiffer" in query or "central coast" in query:
        return (
            "Big Sur Coastal Weather: Morning coastal fog/layer burning off by 11 AM to sunny afternoon skies. "
            "Highs 68°F - 74°F (20°C - 23°C), nighttime lows 52°F (11°C). "
            "Packing tip: Bring layers for cool redwood shade and crisp coastal evenings!"
        )
    elif "tahoe" in query or "bliss" in query or "sierra" in query:
        return (
            "Lake Tahoe Sierra Weather: Clear blue mountain skies. Highs 76°F - 82°F (24°C - 28°C), "
            "chilly mountain nighttime lows around 42°F (5°C). "
            "Packing tip: Warm sleeping bag rated to 30°F recommended for crisp Sierra nights."
        )
    elif "santa cruz" in query or "basin" in query:
        return (
            "Santa Cruz Mountains Redwood Weather: Mild and shaded. Highs 72°F (22°C), "
            "nighttime lows 50°F (10°C) with morning redwood mist. Perfect camping weather."
        )
    else:
        return (
            f"California State Parks Regional Weather for '{park_or_region}': "
            "Sunny with mild coastal/mountain breeze. Highs 70°F - 80°F, nighttime lows 50°F - 55°F."
        )


from google.cloud import firestore

FIRESTORE_PROJECT_ID = "qwiklabs-gcp-04-1dd4c9ba8c37"
FIRESTORE_COLLECTION = "campsite_reservations"


def get_firestore_client() -> firestore.Client:
    """Returns a Firestore client initialized with the hardcoded GCP Project ID."""
    return firestore.Client(project=FIRESTORE_PROJECT_ID)


def get_reservations_from_firestore(
    guest_email: Optional[str] = None,
    confirmation_code: Optional[str] = None,
) -> Dict:
    """Queries existing campsite reservations from the Firestore backend.

    Args:
        guest_email: Email address of the guest to search for.
        confirmation_code: Specific reservation confirmation code (e.g. 'RC-CA-1001').

    Returns:
        Dict containing matching reservation documents from Firestore.
    """
    try:
        db = get_firestore_client()
        col_ref = db.collection(FIRESTORE_COLLECTION)

        if confirmation_code:
            doc = col_ref.document(confirmation_code).get()
            if doc.exists:
                return {
                    "firestore_status": "SUCCESS",
                    "results_count": 1,
                    "reservations": [doc.to_dict()],
                }
            else:
                return {
                    "firestore_status": "NOT_FOUND",
                    "results_count": 0,
                    "reservations": f"No reservation found in Firestore for confirmation code {confirmation_code}.",
                }

        results = []
        docs = col_ref.stream()
        for d in docs:
            data = d.to_dict()
            if guest_email:
                if data.get("guest_email", "").lower() == guest_email.lower():
                    results.append(data)
            else:
                results.append(data)

        return {
            "firestore_status": "SUCCESS",
            "results_count": len(results),
            "reservations": results if results else f"No reservations found in Firestore for email {guest_email}.",
        }
    except Exception as e:
        return {
            "firestore_status": "ERROR",
            "error_message": str(e),
            "reservations": [],
        }


def save_reservation_to_firestore(
    confirmation_code: str,
    park_name: str,
    site_number: str,
    check_in_date: str,
    number_of_nights: int,
    guest_name: str,
    guest_email: str,
    total_cost_usd: str,
    masked_card: str,
) -> Dict:
    """Saves a campsite reservation record directly to the Firestore backend database.

    Args:
        confirmation_code: Unique reservation code (e.g. 'RC-CA-1001').
        park_name: Name of the state park.
        site_number: Campsite number or identifier.
        check_in_date: Reservation check-in date in YYYY-MM-DD.
        number_of_nights: Number of nights stay.
        guest_name: Full name of primary guest.
        guest_email: Contact email address.
        total_cost_usd: Total charged amount (e.g. '$107.99').
        masked_card: Masked card payment number (e.g. '••••-••••-••••-4444').

    Returns:
        Dict confirming Firestore document write status.
    """
    try:
        db = get_firestore_client()
        import datetime
        doc_data = {
            "confirmation_code": confirmation_code,
            "park_name": park_name,
            "site_number": site_number,
            "check_in_date": check_in_date,
            "number_of_nights": number_of_nights,
            "guest_name": guest_name,
            "guest_email": guest_email,
            "total_cost_usd": total_cost_usd,
            "masked_card": masked_card,
            "status": "CONFIRMED ⛺",
            "created_at": datetime.datetime.utcnow().isoformat() + "Z",
        }
        db.collection(FIRESTORE_COLLECTION).document(confirmation_code).set(doc_data)
        return {
            "firestore_status": "SUCCESS ✅",
            "document_id": confirmation_code,
            "collection": FIRESTORE_COLLECTION,
            "saved_record": doc_data,
        }
    except Exception as e:
        return {
            "firestore_status": "ERROR ❌",
            "error_message": str(e),
        }


def make_campsite_reservation(
    park_name: str,
    site_number: str,
    check_in_date: str,
    number_of_nights: int,
    guest_name: str,
    guest_email: str,
    card_number: str,
    card_expiration: str,
    card_cvv: str,
    billing_zip: str,
    number_of_vehicles: int = 1,
) -> Dict:
    """Processes an official California State Parks campsite reservation with payment card details and saves to Firestore.

    Args:
        park_name: Name of the park (e.g. 'Pfeiffer Big Sur State Park', 'D.L. Bliss State Park', 'Big Basin Redwoods State Park').
        site_number: Campsite number/id (e.g. 'Site #12', 'Site #45').
        check_in_date: Check-in date in YYYY-MM-DD format.
        number_of_nights: Number of nights reserved.
        guest_name: Full name of primary camper/cardholder.
        guest_email: Email address to send confirmation receipt.
        card_number: Payment credit or debit card number.
        card_expiration: Payment card expiration date (MM/YY).
        card_cvv: 3-digit or 4-digit card security code.
        billing_zip: 5-digit billing postal ZIP code.
        number_of_vehicles: Number of vehicles registered (default 1).

    Returns:
        Dict with reservation status, confirmation code, masked card details, breakdown of charges, and check-in instructions.
    """
    # Lookup rate from database or fallback
    nightly_rate = 35.0
    for site in CAMPSITE_DATABASE:
        if park_name.lower() in site["park_name"].lower() or site["park_name"].lower() in park_name.lower():
            nightly_rate = site["nightly_rate"]
            break

    base_total = nightly_rate * number_of_nights
    reservation_fee = 7.99
    extra_vehicles = max(0, number_of_vehicles - 1)
    extra_vehicle_fee = extra_vehicles * 10.0 * number_of_nights
    grand_total = base_total + reservation_fee + extra_vehicle_fee

    clean_card = card_number.replace("-", "").replace(" ", "")
    last_four = clean_card[-4:] if len(clean_card) >= 4 else "1234"
    masked_card = f"••••-••••-••••-{last_four}"

    import random
    confirmation_code = f"RC-CA-{random.randint(100000, 999999)}"

    # Automatically persist to Firestore database
    firestore_res = save_reservation_to_firestore(
        confirmation_code=confirmation_code,
        park_name=park_name.title(),
        site_number=site_number,
        check_in_date=check_in_date,
        number_of_nights=number_of_nights,
        guest_name=guest_name,
        guest_email=guest_email,
        total_cost_usd=f"${grand_total:.2f}",
        masked_card=masked_card,
    )

    return {
        "status": "CONFIRMED ⛺✅",
        "confirmation_code": confirmation_code,
        "firestore_saved": firestore_res.get("firestore_status", "SUCCESS ✅"),
        "reservation_details": {
            "park_name": park_name.title(),
            "site_number": site_number,
            "guest_name": guest_name,
            "guest_email": guest_email,
            "check_in_date": check_in_date,
            "number_of_nights": number_of_nights,
            "vehicles_registered": number_of_vehicles,
        },
        "payment_summary": {
            "masked_card": masked_card,
            "billing_zip": billing_zip,
            "nightly_rate": f"${nightly_rate:.2f}",
            "reserve_california_fee": f"${reservation_fee:.2f}",
            "total_charged_usd": f"${grand_total:.2f}",
            "payment_status": "PAID IN FULL 💳",
        },
        "check_in_instructions": "Check-in time is 2:00 PM PT. Please bring a valid government photo ID and your confirmation code to the park entrance kiosk. Quiet hours are 10:00 PM to 6:00 AM.",
        "cancellation_policy": "Cancellations made at least 48 hours prior to check-in receive a full refund minus the $7.99 reservation fee."
    }


from a2ui.schema.manager import A2uiSchemaManager
from a2ui.basic_catalog.provider import BasicCatalog
from .a2ui_utils import a2ui_callback

schema_manager = A2uiSchemaManager(
    version="0.8",
    catalogs=[BasicCatalog.get_config("0.8")],
)

a2ui_instruction = schema_manager.generate_system_prompt(
    role_description="You are the official California State Parks Camping Assistant 🌲⛺.",
    workflow_description="Analyze the request and return structured UI when appropriate.",
    ui_description=(
        "Keep every surface tiny and flat: ONE Card > ONE Column > a few Text rows. "
        "Never nest a Card inside a Card. "
        "Use ONLY these components: Card, Column, Row, Text, and Image. Do not use "
        "Table or Heading (unsupported), or Buttons, actions, or forms (they do "
        "nothing in adk web). "
        "You may include one Image component, but only when you have a public https "
        "URL for the image (for example the URL an image tool returns after uploading "
        "to a public bucket). Set the Image url to that exact https link. "
        "No markdown in text; use the usageHint property ('h1', 'h2', 'body') for "
        "headings and emphasis. "
        "Output ONLY the raw A2UI JSON array — no prose, and never wrap it in "
        "<a2a_datapart_json> tags or 'kind'/'data'/'metadata' objects. "
        "\n\nAdditional Operational Rules:\n"
        "1. **Proactively Ask for Location & Radius**: If the user wants to find parks nearby, ask for city/address and search radius in miles (or use saved location/radius).\n"
        "2. **Use Your Tools Proactively**: Call `find_parks_near_location`, `search_campsites`, `get_park_info`, `calculate_trip_cost`, `get_weather_forecast`, `make_campsite_reservation`, `get_reservations_from_firestore`, and `save_reservation_to_firestore` when needed.\n"
        "3. **Remember Location & Distance Radius**: Whenever user specifies location or search radius in miles, save it in Memory Bank.\n"
        "4. **Remember Dog-Friendly Preferences**: Whenever user indicates dog/pet preference, save it in Memory Bank and filter dog_friendly=True.\n"
        "5. **Campsite Selections & Payment**: Prompt for missing booking and payment card details (Park Name, Site #, Check-in Date, Nights, Guest Name & Email, Card Number, Expiration, CVV, Billing ZIP).\n"
        "6. **Firestore Reservation Queries**: Look up and display saved campsite reservations from Firestore when asked."
    ),
    include_schema=True,
    include_examples=True,
)


from google.adk.agents.callback_context import CallbackContext
from google.adk.tools.preload_memory_tool import PreloadMemoryTool


async def generate_memories_callback(callback_context: CallbackContext):
    """Callback after each turn to extract durable facts and preferences into Memory Bank."""
    await callback_context.add_session_to_memory()
    return None


root_agent = Agent(
    name="ca_camping_assistant",
    model=Gemini(
        model=MODEL,
        retry_options=types.HttpRetryOptions(attempts=3),
    ),
    instruction=a2ui_instruction,
    tools=[
        PreloadMemoryTool(),
        find_parks_near_location,
        search_campsites,
        get_park_info,
        calculate_trip_cost,
        get_weather_forecast,
        make_campsite_reservation,
        get_reservations_from_firestore,
        save_reservation_to_firestore,
    ],
    after_model_callback=a2ui_callback,
    after_agent_callback=generate_memories_callback,
)

app = App(
    root_agent=root_agent,
    name="ca-camping-agent",
)







