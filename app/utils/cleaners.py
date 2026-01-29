# import re

# def clean_menu_items(text: str) -> list[str]:
#     """
#     Cleans LLM output and returns a list of menu items.
#     """
#     items = re.split(r",|\n", text)
#     cleaned = []

#     for item in items:
#         item = re.sub(r"^\d+[\).\-\s]*", "", item).strip()
#         if item:
#             cleaned.append(item)

#     return cleaned


import re

def clean_menu_items(text: str) -> list:
    raw = re.split(r",|\n", text)
    return [item.strip() for item in raw if item.strip()]

