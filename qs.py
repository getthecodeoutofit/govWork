import re

def parse_question(question: str):
    q = question.lower().strip()

    # Compare rainfall between two states
    if "rainfall" in q and ("compare" in q or "difference" in q):
        # capture states — stop before "for", "during", "over", etc.
        match = re.search(r"in\s+([a-z\s]+?)\s+and\s+([a-z\s]+?)(?:\s+for|\s+during|\s+over|$)", q)
        years = re.findall(r"last\s+(\d+)", q)

        if match:
            s1 = match.group(1).strip().title()
            s2 = match.group(2).strip().title()
            # cleanup any trailing extra words (for the last etc.)
            s1 = re.sub(r"\b(for|during|over|last)\b.*", "", s1).strip()
            s2 = re.sub(r"\b(for|during|over|last)\b.*", "", s2).strip()
            states = [s1, s2]
        else:
            states = []

        return {
            "intent": "compare_rainfall",
            "states": states,
            "years": int(years[0]) if years else 5
        }

    # Top crops (etc.) — leave your other blocks here
    else:
        return {"intent": "unknown"}
