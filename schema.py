from pydantic import BaseModel, Field
from typing import List, Optional


class ReviewSchema(BaseModel):
    review_id: str = Field(description="Unique review ID")
    product_id: str = Field(description="Product ID")

    reviewer_name: Optional[str] = None
    rating: Optional[int] = None

    review_title: Optional[str] = None
    review_text: str

    sentiment: str = Field(description="positive, negative, or neutral")

    key_positive_features: List[str]
    key_negative_issues: List[str]

    recommend_product: bool
