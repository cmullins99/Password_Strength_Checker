
import re
from zxcvbn import zxcvbn


def analyze_password(password):
    """Analyze password strength and return security details."""

    if not password:
        return {
            "score": 0,
            "strength": "Weak",
            "length": 0,
            "uppercase": False,
            "lowercase": False,
            "numbers": False,
            "special": False,
            "feedback": "Password cannot be empty."
        }

    results = zxcvbn(password)

    score = results["score"]

    strength_levels = {
        0: "Weak",
        1: "Weak",
        2: "Fair",
        3: "Strong",
        4: "Very Strong"
    }

    return {
        "score": score,
        "strength": strength_levels[score],
        "length": len(password),
        "uppercase": bool(re.search(r"[A-Z]", password)),
        "lowercase": bool(re.search(r"[a-z]", password)),
        "numbers": bool(re.search(r"[0-9]", password)),
        "special": bool(re.search(r"[^A-Za-z0-9]", password)),
        "feedback": results.get("feedback", {}).get(
            "warning", ""
        )
    }
