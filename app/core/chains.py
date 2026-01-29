from langchain_openai import ChatOpenAI 
from app.core.prompts import RESTAURANT_NAME_PROMPT, MENU_PROMPT
from app.config import CANOPY_BASE_URL, DEFAULT_MODEL


def build_chains(api_key: str, temperature: float):
    llm = ChatOpenAI(
        api_key="AjT13DeXoLzokCeRBLT95LR2FUQUX7P_R0mpxlHC2SE",                  
        base_url="https://inference.canopywave.io/v1",          
        model="moonshotai/kimi-k2-thinking",               
        temperature=0
    )

    name_chain = RESTAURANT_NAME_PROMPT | llm
    menu_chain = MENU_PROMPT | llm

    return name_chain, menu_chain



