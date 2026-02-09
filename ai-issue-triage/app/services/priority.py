from app.schemas.priority import PriorityResult

HIGH_KEYWORDS = ["crash", "data loss", "security", "panic"]
MEDIUM_KEYWORDS = ["error", "slow", "incorrect"]
LOW_KEYWORDS = ["typo", "docs", "style"]

def assign_priority(issue_type: str, title: str, body: str) -> PriorityResult:
    text = f"{title} {body}".lower()
    reasons = []

    if issue_type == "bug":
        if any(k in text for k in HIGH_KEYWORDS):
            reasons.append("bug with critical keywords")
            return PriorityResult(priority="high", reasons=reasons)

        if any(k in text for k in MEDIUM_KEYWORDS):
            reasons.append("bug with non-critical impact")
            return PriorityResult(priority="medium", reasons=reasons)

        reasons.append("bug without severity indicators")
        return PriorityResult(priority="medium", reasons=reasons)

    if issue_type == "feature":
        reasons.append("feature request")
        return PriorityResult(priority="low", reasons=reasons)

    if issue_type == "docs":
        reasons.append("documentation change")
        return PriorityResult(priority="low", reasons=reasons)

    return PriorityResult(priority="low", reasons=["default fallback"])
