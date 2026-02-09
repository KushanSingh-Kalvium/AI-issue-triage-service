def suggest_labels(issue_type: str, title: str, body: str) -> list[str]:
    labels = set()
    text = f"{title} {body}".lower()

    labels.add(issue_type)

    if "windows" in text:
        labels.add("windows")
    if "linux" in text:
        labels.add("linux")
    if "mac" in text or "macos" in text:
        labels.add("macos")

    if "crash" in text:
        labels.add("crash")
    if "login" in text:
        labels.add("auth")

    return sorted(labels)
