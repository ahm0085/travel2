from sqlalchemy import insert
from db import engine
from models import places

mock_places = [
    {
        "name": "Eiffel Tower",
        "location": "Paris, France",
        "type": "landmark",
        "rating": 4.8,
        "image_url": "https://images.unsplash.com/photo-eiffel-tower.jpg"
    },
    {
        "name": "Burj Khalifa",
        "location": "Dubai, UAE",
        "type": "landmark",
        "rating": 4.9,
        "image_url": "https://images.unsplash.com/photo-burj-khalifa.jpg"
    },
    {
        "name": "Santorini Beach",
        "location": "Santorini, Greece",
        "type": "beach",
        "rating": 4.7,
        "image_url": "https://images.unsplash.com/photo-santorini.jpg"
    },
    {
        "name": "Machu Picchu",
        "location": "Cusco, Peru",
        "type": "historical",
        "rating": 4.9,
        "image_url": "https://images.unsplash.com/photo-machu-picchu.jpg"
    },
    {
        "name": "Safari Serengeti",
        "location": "Tanzania, Africa",
        "type": "nature",
        "rating": 4.8,
        "image_url": "https://images.unsplash.com/photo-serengeti.jpg"
    },
    {
        "name": "Colosseum",
        "location": "Rome, Italy",
        "type": "historical",
        "rating": 4.7,
        "image_url": "https://images.unsplash.com/photo-colosseum.jpg"
    },
    {
        "name": "Great Barrier Reef",
        "location": "Queensland, Australia",
        "type": "nature",
        "rating": 4.9,
        "image_url": "https://images.unsplash.com/photo-great-barrier-reef.jpg"
    },
    {
        "name": "Tokyo Tower",
        "location": "Tokyo, Japan",
        "type": "landmark",
        "rating": 4.6,
        "image_url": "https://images.unsplash.com/photo-tokyo-tower.jpg"
    },
    {
        "name": "Petra",
        "location": "Ma'an, Jordan",
        "type": "historical",
        "rating": 4.8,
        "image_url": "https://images.unsplash.com/photo-petra.jpg"
    },
    {
        "name": "Bali Rice Terraces",
        "location": "Bali, Indonesia",
        "type": "nature",
        "rating": 4.6,
        "image_url": "https://images.unsplash.com/photo-bali.jpg"
    },
]

def seed_places():
    with engine.connect() as conn:
        conn.execute(insert(places), mock_places)
        conn.commit()
        print("✅ Places seeded successfully!")

if __name__ == "__main__":
    seed_places()