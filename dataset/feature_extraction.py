def extract_features(url):
    features = {}

    features["url_length"] = len(url)
    features["has_https"] = url.startswith("https")
    features["has_at_symbol"] = "@" in url
    features["has_hyphen"] = "-" in url
    features["dot_count"] = url.count(".")
    features["slash_count"] = url.count("/")
    features["digit_count"] = sum(c.isdigit() for c in url)

    features["question_mark"] = "?" in url
    features["equal_symbol"] = "=" in url
    features["underscore"] = "_" in url
    features["percent_symbol"] = "%" in url
    features["ampersand"] = "&" in url
    features["url_starts_http"] = url.startswith("http://")
    features["url_starts_https"] = url.startswith("https://")
    features["url_length_gt_50"] = len(url) > 50

    features["contains_login"] = "login" in url.lower()
    features["contains_verify"] = "verify" in url.lower()
    features["contains_bank"] = "bank" in url.lower()
    features["contains_paypal"] = "paypal" in url.lower()
    features["contains_secure"] = "secure" in url.lower()
    features["contains_update"] = "update" in url.lower()
    features["contains_free"] = "free" in url.lower()
    features["contains_gift"] = "gift" in url.lower()
    return features