import streamlit as st, requests, os, pandas as pd
API_URL = os.getenv('MWALIMU_API','http://localhost:8000')
def app():
    st.header('Dashboard — Usage & Feedback')
    try:
        r = requests.get(f'{API_URL}/metrics', timeout=10)
        data = r.json()
        rows = data.get('feedback_summary', [])
        df = pd.DataFrame(rows, columns=['subject','count','sum_thumbs'])
        st.dataframe(df)
        st.metric('Total feedback entries', df['count'].sum() if not df.empty else 0)
    except Exception as e:
        st.error('Could not fetch metrics: ' + str(e))
