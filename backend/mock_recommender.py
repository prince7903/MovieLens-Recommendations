import pandas as pd
import numpy as np
from typing import Dict, Any
import asyncio

async def recommend_n_movies(
    num_recs: int,
    user: str,
    model_type: str = "personalized",
    genres: list = None,
    content_types: list = None,
    min_release_year: int = 1900,
    max_release_year: int = 2024,
    min_runtime: int = 0,
    max_runtime: int = 300,
    popularity: str = "any",
    highly_rated: bool = False,
) -> Dict[str, Any]:
    """Mock recommendation function."""
    
    # Mock movie recommendations
    mock_recommendations = [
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
            "predicted_rating": 4.2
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
            "predicted_rating": 4.1
        },
        {
            "movie_id": 3,
            "title": "Pulp Fiction",
            "release_year": 1994,
            "runtime": 154,
            "genres": "Crime, Drama",
            "letterboxd_rating": 4.3,
            "letterboxd_rating_count": 450000,
            "poster": "https://example.com/poster3.jpg",
            "url": "https://letterboxd.com/film/pulp-fiction/",
            "predicted_rating": 4.0
        }
    ]
    
    # Limit to requested number
    recommendations = mock_recommendations[:num_recs]
    
    return {
        "recommendations": pd.DataFrame(recommendations),
        "user": user
    }

def merge_recommendations(num_recs: int, all_recommendations: list) -> pd.DataFrame:
    """Mock merge recommendations function."""
    if not all_recommendations:
        return pd.DataFrame()
    
    # Just return the first user's recommendations for simplicity
    return all_recommendations[0]["recommendations"].head(num_recs)