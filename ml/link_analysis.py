import urllib.parse
import difflib
import re

PROTECTED_DOMAINS = [
    "sbi.co.in",
    "onlinesbi.sbi",
    "hdfcbank.com",
    "icicibank.com",
    "axisbank.com",
    "pnbindia.in",
    "indiapost.gov.in",
    "epfindia.gov.in",
    "incometax.gov.in",
    "bsnl.co.in",
    "mahadiscom.in"
]

SUSPICIOUS_TLDS = ['.xyz', '.top', '.tk', '.ml', '.ga', '.cf', '.gq', '.online', '.site', '.cc', '.buzz']
SHORTENERS = ["bit.ly", "tinyurl.com", "t.co", "goo.gl", "ow.ly", "is.gd", "buff.ly", "cutt.ly"]

def check_typosquatting(domain):
    """Checks if the domain is trying to typosquat a protected domain."""
    for protected in PROTECTED_DOMAINS:
        if domain == protected:
            return False, None
            
        # Check edit distance for typos (e.g. sbi.co.in vs sbii.co.in)
        ratio = difflib.SequenceMatcher(None, domain, protected).ratio()
        if 0.85 < ratio < 1.0:
            return True, protected
            
        # Check brand-in-subdomain (e.g. sbi.update-kyc.com)
        brand_name = protected.split('.')[0]
        if brand_name in domain and domain != protected:
            # exclude legitimate subdomains like retail.onlinesbi.sbi
            if not domain.endswith("." + protected): 
                return True, protected
            
    return False, None

def analyze_link(url: str):
    """
    Analyzes a URL for typosquatting, suspicious TLDs, and shorteners.
    Returns G/A/R verdict and reason.
    """
    original_url = url.strip()
    if not original_url.startswith("http"):
        url = "http://" + original_url
    else:
        url = original_url
        
    try:
        parsed = urllib.parse.urlparse(url)
        domain = parsed.netloc.lower()
    except Exception:
        return {"verdict": "Amber", "reason": "Could not parse URL format."}
        
    if not domain:
        return {"verdict": "Amber", "reason": "Invalid link format."}
        
    # Remove port if present
    if ":" in domain:
        domain = domain.split(":")[0]
        
    # Remove www.
    if domain.startswith("www."):
        domain = domain[4:]
        
    # 1. Check IP address as domain
    if re.match(r"^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$", domain):
        return {
            "verdict": "Red",
            "reason": "Legitimate websites do not use raw IP numbers.",
            "domain": domain,
            "tactics": ["IP Domain Masking"]
        }
        
    # 2. Check for URL Shorteners
    if domain in SHORTENERS:
        return {
            "verdict": "Amber",
            "reason": "This is a shortened link. The destination is hidden.",
            "domain": domain,
            "tactics": ["URL Shortener"]
        }
        
    # 3. Check Suspicious TLDs
    if any(domain.endswith(tld) for tld in SUSPICIOUS_TLDS):
        return {
            "verdict": "Red",
            "reason": "This website uses an untrusted extension often used by scammers.",
            "domain": domain,
            "tactics": ["Suspicious TLD"]
        }
        
    # 4. Check Typosquatting / Brand impersonation
    is_squatter, targeted_brand = check_typosquatting(domain)
    if is_squatter:
        return {
            "verdict": "Red",
            "reason": f"This website is impersonating {targeted_brand}. Do not enter details.",
            "domain": domain,
            "tactics": ["Brand Impersonation / Typosquatting"]
        }
        
    # For MVP, if it passes these, return Green
    return {
        "verdict": "Green",
        "reason": "No obvious scam indicators, but always stay alert.",
        "domain": domain,
        "tactics": []
    }
