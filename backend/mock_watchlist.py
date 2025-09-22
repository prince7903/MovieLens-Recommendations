import pandas as pd
from typing import List, Dict, Any
import asyncio

async def get_user_watchlist_picks(
    user_list: List[str],
    overlap: bool,
    pick_type: str,
    model_type: str,
    num_picks: int
) -> List[Dict[str, Any]]:
    """Mock watchlist picks function."""
    
    mock_picks = [
        {
            "movie_id": 1,
            "title": "The Shawshank Redemption",
            "release_year": 1994,
            "runtime": 142,
            "genres": "Drama",
            "letterboxd_rating": 4.5,
            "letterboxd_rating_count": 500000,
            "poster": "https://example.com/poster1.jpg",
            "url": "https://letterboxd.com/film/the-shawshank-redemption/",
            "predicted_rating": 4.2 if pick_type == "recommendations" else None
        },
        {
            "movie_id": 2,
            "title": "The Godfather",
            "release_year": 1972,
            "runtime": 175,
            "genres": "Crime, Drama",
            "letterboxd_rating": 4.4,
            "letterboxd_rating_count": 400000,
            "poster": "https://example.com/poster2.jpg",
            "url": "https://letterboxd.com/film/the-godfather/",
            "predicted_rating": 4.1 if pick_type == "recommendations" else None
        }
    ]
    
    return mock_picks[:num_picks]