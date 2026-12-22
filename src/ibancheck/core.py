"""Pure functions behind the ibancheck tools (no MCP dependency, easy to test)."""
LENGTHS = {"AD": 24, "AT": 20, "BE": 16, "CH": 21, "CZ": 24, "DE": 22, "DK": 18, "EE": 20, "ES": 24, "FI": 18,
           "FR": 27, "GB": 22, "GR": 27, "HR": 21, "HU": 28, "IE": 22, "IS": 26, "IT": 27, "LT": 20, "LU": 20,
           "LV": 21, "MT": 31, "NL": 18, "NO": 15, "PL": 28, "PT": 25, "RO": 24, "SE": 24, "SI": 19, "SK": 24}

def _num(s: str) -> int:
    return int("".join(str(int(c, 36)) for c in s))

def normalize(iban: str) -> str:
    """Upper-case and strip spaces and dashes."""
    return "".join(c for c in iban.upper() if c.isalnum())

def validate(iban: str) -> dict:
    """Validate an IBAN; returns ok plus the reason when it fails."""
    s = normalize(iban)
    cc = s[:2]
    if cc not in LENGTHS: return {"ok": False, "reason": f"unknown or unsupported country {cc}"}
    if len(s) != LENGTHS[cc]: return {"ok": False, "reason": f"{cc} IBANs have {LENGTHS[cc]} characters, got {len(s)}"}
    if _num(s[4:] + s[:4]) % 97 != 1: return {"ok": False, "reason": "check digits do not match"}
    return {"ok": True, "country": cc, "formatted": " ".join(s[i:i + 4] for i in range(0, len(s), 4))}

def check_digits(country: str, bban: str) -> str:
    """Compute the two IBAN check digits for a country code and BBAN."""
    return f"{98 - _num(normalize(bban) + country.upper() + '00') % 97:02d}"
