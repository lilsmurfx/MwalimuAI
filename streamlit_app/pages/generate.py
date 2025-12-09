import streamlit as st, requests, os, json
API_URL = os.getenv('MWALIMU_API','http://localhost:8000')
def app():
    st.header('Generate content')
    grade = st.selectbox('Grade', [2,3,4], index=0)
    subject = st.selectbox('Subject', ['Math','English','Swahili'])
    topic = st.text_input('Topic / Competency', value='Addition within 100' if subject=='Math' else 'Reading comprehension')
    language = st.selectbox('Language', ['English','Swahili','Sheng'])
    mode = st.selectbox('Mode', ['lesson','quiz','solution','translate'])
    if st.button('Generate'):
        payload = {'grade':grade,'subject':subject,'topic':topic,'language':language,'mode':mode}
        try:
            r = requests.post(f'{API_URL}/generate', json=payload, timeout=20)
            data = r.json()
            st.subheader('Output')
            if 'result' in data and isinstance(data['result'], dict) and 'text' in data['result']:
                st.text_area('Result', data['result']['text'], height=400)
            else:
                # show the result field or sample
                st.text_area('Result', json.dumps(data.get('result') or data.get('sample') or data, indent=2), height=400)
            # Save feedback buttons
            col1, col2 = st.columns(2)
            if col1.button('👍 Good'):
                requests.post(f'{API_URL}/feedback', json={'grade':grade,'subject':subject,'topic':topic,'thumbs':1,'comment':''})
                st.success('Thanks for the feedback!')
            if col2.button('👎 Bad'):
                requests.post(f'{API_URL}/feedback', json={'grade':grade,'subject':subject,'topic':topic,'thumbs':0,'comment':'needs improvement'})
                st.info('Thanks, we recorded that.')
        except Exception as e:
            st.error('Error calling backend: ' + str(e))
