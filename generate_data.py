"""
generate_data.py

Generates synthetic product reviews and saves them to sample_reviews.txt.
Useful for testing the extractor without needing real review data.
"""

import random

POSITIVE_REVIEWS = [
    "Amazing product! Battery lasts forever and the build quality is excellent.",
    "Absolutely love it! Comfortable, stylish, and works perfectly out of the box.",
    "Best purchase I've made this year. Fast delivery and top-notch quality.",
    "Works exactly as described. The design is sleek and performance is outstanding.",
    "Highly recommend! Setup was easy and the sound quality is incredible.",
]

NEGATIVE_REVIEWS = [
    "Terrible quality. Broke after just 2 days. Totally not worth the price.",
    "Very disappointing. App crashes constantly and the connection keeps dropping.",
    "Stopped working after a week. Customer support was unhelpful. Avoid!",
    "Poor build quality. Feels very cheap and flimsy. Would not recommend.",
    "Waste of money. Does not work as advertised. Returning immediately.",
]

NEUTRAL_REVIEWS = [
    "It's okay. Sound is decent but the build feels a bit cheap.",
    "Does the job. Nothing special, but not terrible either.",
    "Average product. Works fine but the battery life could be better.",
    "Setup was tricky but once working, it performs adequately.",
    "Mixed feelings. Good features but a few minor quality issues.",
]


def generate_reviews(num_reviews: int = 10, output_file: str = "sample_reviews.txt"):
    """
    Generate a mix of positive, negative, and neutral reviews
    and write them to a text file (one review per line).
    """
    all_reviews = POSITIVE_REVIEWS + NEGATIVE_REVIEWS + NEUTRAL_REVIEWS
    selected = random.choices(all_reviews, k=num_reviews)

    with open(output_file, "w", encoding="utf-8") as f:
        for review in selected:
            f.write(review.strip() + "\n")

    print(f"✅ Generated {num_reviews} reviews → saved to '{output_file}'")


if __name__ == "__main__":
    generate_reviews(num_reviews=10)
