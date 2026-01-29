# # # def validate_api_key(api_key: str) -> bool:
# # #     return bool(api_key and api_key.startswith("sk-"))


# # # def validate_cuisine(cuisine: str) -> bool:
# # #     return isinstance(cuisine, str) and len(cuisine) > 0


# # def validate_api_key(key: str) -> bool:
# #     return bool(key and key.startswith("sk-"))


# def validate_api_key(key: str) -> bool:
#     # Accept any non-empty API key (OpenAI / Canopy / Wave / others)
#     return bool(key and len(key.strip()) > 10)



# def validate_api_key(key: str) -> bool:
#     return bool(key)


# app/utils/validators.py

def validate_api_key(key: str) -> bool:
    return isinstance(key, str) and len(key.strip()) > 20
