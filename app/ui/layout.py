# import streamlit as st


# def set_page_config():
#     st.set_page_config(
#         page_title="ChefGPT",
#         page_icon="👨‍🍳",
#         layout="centered"
#     )


# def load_css():
#     st.markdown(
#         """
#         <style>
#             .stApp {
#                 background-color: #f8f9fa;
#             }

#             .app-title {
#                 text-align: center;
#                 font-size: 3rem;
#                 font-weight: 700;
#                 margin-bottom: 0.2rem;
#             }

#             .app-subtitle {
#                 text-align: center;
#                 color: #666;
#                 margin-bottom: 2rem;
#             }

#             .restaurant-card {
#                 padding: 2rem;
#                 border-radius: 16px;
#                 background-color: white;
#                 box-shadow: 0 10px 25px rgba(0,0,0,0.05);
#                 margin-bottom: 2rem;
#                 text-align: center;
#                 border-top: 5px solid #ff4b4b;
#             }

#             .menu-item-card {
#                 background-color: white;
#                 padding: 16px;
#                 border-radius: 12px;
#                 border-left: 5px solid #ff4b4b;
#                 margin-bottom: 12px;
#                 box-shadow: 0 4px 12px rgba(0,0,0,0.04);
#             }

#             footer {
#                 text-align: center;
#                 color: #999;
#                 font-size: 0.8rem;
#                 margin-top: 3rem;
#             }
#         </style>
#         """,
#         unsafe_allow_html=True
#     )


# def render_header():
#     st.markdown(
#         "<div class='app-title'>👨‍🍳 ChefGPT</div>",
#         unsafe_allow_html=True
#     )
#     st.markdown(
#         "<div class='app-subtitle'>AI-powered restaurant branding & menu generator</div>",
#         unsafe_allow_html=True
#     )
#     st.divider()


# def render_footer():
#     st.markdown(
#         """
#         <footer>
#             Built with ❤️ using LangChain & Streamlit
#         </footer>
#         """,
#         unsafe_allow_html=True
#     )


import streamlit as st

def render_header():
    st.markdown(
        "<h1 style='text-align:center'>👨‍🍳 ChefGPT</h1>",
        unsafe_allow_html=True
    )

def render_footer():
    st.markdown(
        "<hr><center>Built with ❤️ using LangChain & Streamlit</center>",
        unsafe_allow_html=True
    )
