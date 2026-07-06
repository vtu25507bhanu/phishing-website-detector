cat > typosquat.py << 'EOF'
from urllib.parse import urlparse

POPULAR_BRANDS = [
    "google.com", "youtube.com", "facebook.com", "instagram.com", "whatsapp.com",
    "amazon.com", "apple.com", "microsoft.com", "netflix.com", "paypal.com",
    "linkedin.com", "twitter.com", "github.com", "wikipedia.org", "yahoo.com",
    "outlook.com", "gmail.com", "dropbox.com", "adobe.com", "spotify.com",
    "reddit.com", "ebay.com", "chase.com", "bankofamerica.com", "wellsfargo.com",
    "citibank.com", "hdfcbank.com", "icicibank.com", "sbi.co.in", "irctc.co.in",
    "flipkart.com", "myntra.com", "paytm.com", "phonepe.com", "zoom.us",
    "salesforce.com", "slack.com", "shopify.com", "walmart.com", "target.com"
]

def levenshtein_distance(a: str, b: str) -> int:
    """Classic edit-distance DP, no external library needed."""
    m, n = len(a), len(b)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            cost = 0 if a[i - 1] == b[j - 1] else 1
            dp[i][j] = min(
                dp[i - 1][j] + 1,      # deletion
                dp[i][j - 1] + 1,      # insertion
                dp[i - 1][j - 1] + cost  # substitution
            )
    return dp[m][n]

def extract_domain(url: str) -> str:
    domain = urlparse(url).netloc.lower()
    if domain.startswith("www."):
        domain = domain[4:]
    return domain

def check_typosquatting(url: str, max_distance: int = 2) -> dict:
    """
    Compares the URL's domain against a list of popular brand domains.
    Returns a match if the domain is suspiciously close (but not identical)
    to a known brand -- a classic typosquatting signal.
    """
    domain = extract_domain(url)

    best_match = None
    best_distance = None

    for brand in POPULAR_BRANDS:
        if domain == brand:
            return {"is_typosquat": False, "matched_brand": None, "distance": None}

        distance = levenshtein_distance(domain, brand)
        if best_distance is None or distance < best_distance:
            best_distance = distance
            best_match = brand

    if best_distance is not None and 0 < best_distance <= max_distance:
        return {
            "is_typosquat": True,
            "matched_brand": best_match,
            "distance": best_distance
        }

    return {"is_typosquat": False, "matched_brand": None, "distance": None}
EOF