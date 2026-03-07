# model.py
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# List of all product names in your shop
product_names = [
    "Prism Tee",
    "Leather Jacket Classic",
    "Chrome Hoodies",
    "Experimental Denim",
    "Crazy Sneakers",
    "Sports Jacket",
    "Tank Top",
    "Leather Pants",
]

# Suggestions can be same as product_names or more detailed strings
suggestions = [
    "Try Prism Tee for casual style",
    "Leather Jacket Classic - perfect for winter",
    "Chrome Hoodies for everyday comfort",
    "Experimental Denim - edgy fashion",
    "Crazy Sneakers to complete your outfit",
    "Sports Jacket - sporty and stylish",
    "Tank Top - perfect for summer",
    "Leather Pants for a bold look",
]

outfit_recommendations = {
    "Leather Jacket Classic": [
        "Experimental Denim",
        "Chrome Sneakers"
    ],
    "Prism Tee": [
        "Experimental Denim",
        "Crazy Sneakers"
    ],
    "Chrome Hoodies": [
        "Experimental Denim",
        "Crazy Sneakers"
    ],
    "Tank Top": [
        "Leather Pants",
        "Crazy Sneakers"
    ],
}

# Create TF-IDF vectorizer and precompute vectors for all products
vectorizer = TfidfVectorizer().fit(product_names)
vectors = vectorizer.transform(product_names)

def suggest_product(product: str, top_n: int = 1):
    """
    Return top_n suggestions similar to the given product.
    Excludes the product itself.
    """
    query_vec = vectorizer.transform([product])
    similarity = cosine_similarity(query_vec, vectors).flatten()

    # Exclude the product itself if it exists
    try:
        index_to_exclude = product_names.index(product)
        similarity[index_to_exclude] = -1  # make sure it won't be picked
    except ValueError:
        pass

    # Get top N indices with highest similarity
    top_indices = similarity.argsort()[::-1][:top_n]

    return [suggestions[i] for i in top_indices]

def suggest_outfit(product):
    if product in outfit_recommendations:
        return {
            "outfit": [product] + outfit_recommendations[product]
        }

    return {
        "outfit": [product]
    }