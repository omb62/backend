import re

def parse_malaysia_id(text: str) -> dict:
    result = {}

    match = re.search(r"\b\d{6}-\d{2}-\d{4}\b", text)
    if match:
        result["national_id_number"] = match.group(0)

    result["raw_text"] = text
    return result
