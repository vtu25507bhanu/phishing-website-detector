import re
from urllib.parse import urlparse

SHORTENERS = r"bit\.ly|goo\.gl|shorte\.st|tinyurl|ow\.ly|t\.co|is\.gd|buff\.ly|adf\.ly"

def having_ip(url):
    pattern = r'(([01]?\d\d?|2[0-4]\d|25[0-5])\.){3}([01]?\d\d?|2[0-4]\d|25[0-5])'
    return 1 if re.search(pattern, url) else 0

def url_length(url):
    if len(url) < 54:
        return 0
    elif len(url) <= 75:
        return 1
    return 2

def having_at_symbol(url):
    return 1 if '@' in url else 0

def double_slash_redirect(url):
    return 1 if url.rfind('//') > 6 else 0

def prefix_suffix(url):
    domain = urlparse(url).netloc
    return 1 if '-' in domain else 0

def sub_domain_count(url):
    domain = urlparse(url).netloc
    dots = domain.count('.')
    if dots == 1:
        return 0
    elif dots == 2:
        return 1
    return 2

def is_shortened(url):
    return 1 if re.search(SHORTENERS, url) else 0

def has_https(url):
    return 1 if urlparse(url).scheme == 'https' else 0

def has_port(url):
    return 1 if ':' in urlparse(url).netloc else 0

def count_digits(url):
    return sum(c.isdigit() for c in url)

def count_special(url, ch):
    return url.count(ch)

def extract_features(url: str) -> list:
    """Returns a fixed-order feature vector for a single URL."""
    return [
        having_ip(url),
        url_length(url),
        having_at_symbol(url),
        double_slash_redirect(url),
        prefix_suffix(url),
        sub_domain_count(url),
        is_shortened(url),
        has_https(url),
        has_port(url),
        count_digits(url),
        count_special(url, '-'),
        count_special(url, '?'),
        count_special(url, '='),
        count_special(url, '&'),
        count_special(url, '.'),
        len(url),
    ]

FEATURE_NAMES = [
    "having_ip", "url_length", "at_symbol", "double_slash",
    "prefix_suffix", "sub_domain", "shortened", "https",
    "port", "digit_count", "dash_count", "q_count",
    "eq_count", "amp_count", "dot_count", "total_len"
]