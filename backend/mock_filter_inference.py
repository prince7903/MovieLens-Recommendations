import asyncio
from typing import Any

class MockFilters:
    def __init__(self):
        self.model_type = "personalized"
        self.genres = ["Drama", "Crime"]
        self.content_types = ["movie"]
        self.min_release_year = 1970
        self.max_release_year = 2024
        self.min_runtime = 90
        self.max_runtime = 180
        self.popularity = "any"
        self.highly_rated = True

async def generate_recommendation_filters(prompt: str) -> MockFilters:
    """Mock filter inference function."""
    return MockFilters()