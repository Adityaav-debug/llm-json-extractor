# JSON Schema Definition

This project extracts structured data from product reviews.

## Fields

- review_id: string
- product_id: string
- reviewer_name: string (optional)
- rating: integer (1–5)

- review_title: string (optional)
- review_text: string

- sentiment: "positive" | "negative" | "neutral"

- key_positive_features: list of strings
- key_negative_issues: list of strings

- recommend_product: boolean
