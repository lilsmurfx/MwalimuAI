import streamlit as st
from pages import home, generate, admin, dashboard
st.set_page_config(page_title='MwalimuAI', layout='wide')
PAGES = {
    'Home': home,
    'Generate': generate,
    'Dashboard': dashboard,
    'Admin': admin
}
st.sidebar.title('MwalimuAI')
choice = st.sidebar.radio('Navigation', list(PAGES.keys()))
page = PAGES[choice]
page.app()

