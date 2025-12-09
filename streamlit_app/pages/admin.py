import streamlit as st, requests, os
API_URL = os.getenv('MWALIMU_API','http://localhost:8000')
def app():
    st.header('Admin Portal — Simple')
    pwd = st.text_input('Admin password', type='password')
    if pwd == 'admin123':  # demo password
        st.success('Authenticated')
        if st.button('Rebuild FAISS index (demo)'):
            try:
                # call backend endpoint to rebuild (not implemented) - placeholder
                st.info('Rebuild triggered (placeholder)')
            except Exception as e:
                st.error('Error: ' + str(e))
        st.markdown('**Admin actions**\n- View metrics on Dashboard\n- Trigger data refresh (future)')
    elif pwd:
        st.error('Wrong password')
    else:
        st.info('Enter admin password to view admin actions (demo password: admin123)')
