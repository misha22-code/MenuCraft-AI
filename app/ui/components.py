# import streamlit as st


# def restaurant_card(restaurant_name: str):
#     st.markdown(
#         f"""
#         <div class="restaurant-card">
#             <p style="letter-spacing:2px; color:#888; font-size:0.75rem;">
#                 ESTABLISHED 2026
#             </p>
#             <h1 style="margin:0; font-family:serif;">
#                 {restaurant_name}
#             </h1>
#         </div>
#         """,
#         unsafe_allow_html=True
#     )


# def menu_item_card(item: str):
#     st.markdown(
#         f"""
#         <div class="menu-item-card">
#             <span style="font-weight:600; color:#333;">
#                 {item}
#             </span>
#         </div>
#         """,
#         unsafe_allow_html=True
#     )



import streamlit as st
from app.utils.cleaners import clean_menu_items

def render_menu(data: dict):
    st.success(data["restaurant"])

    items = clean_menu_items(data["menu"])
    for item in items:
        st.write("🍽️", item)
