"""Seed script to populate Firestore database with initial campsite reservations."""
from google.cloud import firestore

PROJECT_ID = "qwiklabs-gcp-04-1dd4c9ba8c37"
COLLECTION_NAME = "campsite_reservations"

def seed_database():
    print(f"Connecting to Firestore for project '{PROJECT_ID}'...")
    db = firestore.Client(project=PROJECT_ID)
    collection_ref = db.collection(COLLECTION_NAME)

    seeded_reservations = [
        {
            "confirmation_code": "RC-CA-1001",
            "park_name": "Pfeiffer Big Sur State Park",
            "site_number": "Site #12",
            "check_in_date": "2026-09-15",
            "number_of_nights": 2,
            "guest_name": "Jane Doe",
            "guest_email": "jane@example.com",
            "total_cost_usd": "$107.99",
            "masked_card": "••••-••••-••••-4444",
            "status": "CONFIRMED ⛺",
            "created_at": "2026-08-13T20:00:00Z",
        },
        {
            "confirmation_code": "RC-CA-1002",
            "park_name": "D.L. Bliss State Park",
            "site_number": "Site #45",
            "check_in_date": "2026-10-01",
            "number_of_nights": 3,
            "guest_name": "Alex Rivera",
            "guest_email": "alex@example.com",
            "total_cost_usd": "$157.99",
            "masked_card": "••••-••••-••••-8888",
            "status": "CONFIRMED ⛺",
            "created_at": "2026-08-13T21:15:00Z",
        },
        {
            "confirmation_code": "RC-CA-1003",
            "park_name": "Big Basin Redwoods State Park",
            "site_number": "Site #08",
            "check_in_date": "2026-10-12",
            "number_of_nights": 2,
            "guest_name": "Taylor Swift",
            "guest_email": "taylor@example.com",
            "total_cost_usd": "$97.99",
            "masked_card": "••••-••••-••••-1989",
            "status": "CONFIRMED ⛺",
            "created_at": "2026-08-13T22:00:00Z",
        },
    ]

    for item in seeded_reservations:
        doc_ref = collection_ref.document(item["confirmation_code"])
        doc_ref.set(item)
        print(f"Seeded reservation: {item['confirmation_code']} ({item['park_name']}) for {item['guest_name']}")

    print("Firestore seeding complete! 🎉")

if __name__ == "__main__":
    seed_database()
