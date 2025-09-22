import pandas as pd
import asyncio

async def get_user_dataframe(username: str, movie_data: pd.DataFrame, update_urls: bool = False) -> pd.DataFrame:
    """Mock user dataframe function."""
    
    # Mock user ratings data
    mock_user_data = [
        {
            "movie_id": 1,
            "user_rating": 4.5,
            "liked": True,
            "url": "https://letterboxd.com/film/the-shawshank-redemption/",
            "username": username,
            "title": "The Shawshank Redemption",
            "release_year": 1994,
            "runtime": 142,
            "genres": "Drama",
            "letterboxd_rating": 4.5,
            "letterboxd_rating_count": 500000
        },
        {
            "movie_id": 2,
            "user_rating": 4.0,
            "liked": True,
            "url": "https://letterboxd.com/film/the-godfather/",
            "username": username,
            "title": "The Godfather",
            "release_year": 1972,
            "runtime": 175,
            "genres": "Crime, Drama",
            "letterboxd_rating": 4.4,
            "letterboxd_rating_count": 400000
        }
    ]
    
    return pd.DataFrame(mock_user_data)