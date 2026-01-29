

from langchain_openai import ChatOpenAI
from app.core.prompts import RESTAURANT_NAME_PROMPT, MENU_PROMPT
from app.config import CANOPY_BASE_URL, DEFAULT_MODEL

llm = ChatOpenAI(
        api_key="AjT13DeXoLzokCeRBLT95LR2FUQUX7P_R0mpxlHC2SE",                  
        base_url="https://inference.canopywave.io/v1",          
        model="moonshotai/kimi-k2-thinking",               
        temperature=0
    )

llm.invoke("what is ai")
