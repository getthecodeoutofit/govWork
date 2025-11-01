
import re

def parse_question(question: str):
    q = question.lower().strip()

    # Intent: Get yield of a specific crop in a taluk
    match_get_yield = re.search(r"what is the yield of (.*) in (.*)", q)
    if match_get_yield:
        crop = match_get_yield.group(1).strip()
        taluk = match_get_yield.group(2).strip().title()
        return {
            "intent": "get_yield",
            "crop": crop,
            "taluk": taluk
        }

    # Intent: Compare yield of two crops in a taluk
    match_compare_yield = re.search(r"compare the yield of (.*) and (.*) in (.*)", q)
    if match_compare_yield:
        crop1 = match_compare_yield.group(1).strip()
        crop2 = match_compare_yield.group(2).strip()
        taluk = match_compare_yield.group(3).strip().title()
        return {
            "intent": "compare_yield",
            "crop1": crop1,
            "crop2": crop2,
            "taluk": taluk
        }

    return {"intent": "unknown"}
