import pandas as pd
import numpy as np
from typing import Dict, Any, Sequence

# Mock movie data
MOCK_MOVIES = [
    {
        "movie_id": 1,
        "url": "https://letterboxd.com/film/the-shawshank-redemption/",
        "title": "The Shawshank Redemption",
        "release_year": 1994,
        "runtime": 142,
        "genres": "Drama",
        "country_of_origin": 1,
        "content_type": "movie",
        "letterboxd_rating": 4.5,
        "letterboxd_rating_count": 500000,
        "poster": "https://example.com/poster1.jpg",
        "is_action": 0, "is_adventure": 0, "is_animation": 0, "is_comedy": 0,
        "is_crime": 1, "is_documentary": 0, "is_drama": 1, "is_family": 0,
        "is_fantasy": 0, "is_history": 0, "is_horror": 0, "is_music": 0,
        "is_mystery": 0, "is_romance": 0, "is_science_fiction": 0,
        "is_tv_movie": 0, "is_thriller": 0, "is_war": 0, "is_western": 0,
        "is_movie": 1
    },
    {
        "movie_id": 2,
        "url": "https://letterboxd.com/film/the-godfather/",
        "title": "The Godfather",
        "release_year": 1972,
        "runtime": 175,
        "genres": "Crime, Drama",
        "country_of_origin": 1,
        "content_type": "movie",
        "letterboxd_rating": 4.4,
        "letterboxd_rating_count": 400000,
        "poster": "https://example.com/poster2.jpg",
        "is_action": 0, "is_adventure": 0, "is_animation": 0, "is_comedy": 0,
        "is_crime": 1, "is_documentary": 0, "is_drama": 1, "is_family": 0,
        "is_fantasy": 0, "is_history": 0, "is_horror": 0, "is_music": 0,
        "is_mystery": 0, "is_romance": 0, "is_science_fiction": 0,
        "is_tv_movie": 0, "is_thriller": 0, "is_war": 0, "is_western": 0,
        "is_movie": 1
    },
    {
        "movie_id": 3,
        "url": "https://letterboxd.com/film/pulp-fiction/",
        "title": "Pulp Fiction",
        "release_year": 1994,
        "runtime": 154,
        "genres": "Crime, Drama",
        "country_of_origin": 1,
        "content_type": "movie",
        "letterboxd_rating": 4.3,
        "letterboxd_rating_count": 450000,
        "poster": "https://example.com/poster3.jpg",
        "is_action": 0, "is_adventure": 0, "is_animation": 0, "is_comedy": 0,
        "is_crime": 1, "is_documentary": 0, "is_drama": 1, "is_family": 0,
        "is_fantasy": 0, "is_history": 0, "is_horror": 0, "is_music": 0,
        "is_mystery": 0, "is_romance": 0, "is_science_fiction": 0,
        "is_tv_movie": 0, "is_thriller": 1, "is_war": 0, "is_western": 0,
        "is_movie": 1
    }
]

def get_movie_data() -> pd.DataFrame:
    """Returns mock movie data."""
    return pd.DataFrame(MOCK_MOVIES)

def get_user_list() -> Sequence[str]:
    """Returns mock user list."""
    return ["testuser", "moviefan", "cinephile"]

def get_application_metrics() -> Sequence[Dict[str, Any]]:
    """Returns mock application metrics."""
    return [
        {"date": "2024-01-01", "num_users": 100, "total_uses": 500},
        {"date": "2024-01-02", "num_users": 105, "total_uses": 520}
    ]

def update_user_log(user: str) -> None:
    """Mock user log update."""
    pass

def update_many_user_logs(users: Sequence[str]) -> None:
    """Mock multiple user log update."""
    pass

def update_user_statistics(user: str, user_stats: Dict[str, Any]) -> None:
    """Mock user statistics update."""
    pass