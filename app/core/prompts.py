from langchain_core.prompts import PromptTemplate

RESTAURANT_NAME_PROMPT = PromptTemplate.from_template(
    "Suggest a UNIQUE, creative, fancy restaurant name for {cuisine} cuisine."
)

MENU_PROMPT = PromptTemplate.from_template(
    "Create a diverse menu with 5 distinct dishes for a restaurant named {restaurant}. "
    "Return only a comma-separated list."
)
