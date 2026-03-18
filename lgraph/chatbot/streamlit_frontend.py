from langchain_core.messages import HumanMessage
import streamlit as st
from langgraph_backend import app

user_config={'configurable':{'thread_id':'thread-1'}}


if 'message_history' not in st.session_state:
    st.session_state['message_history']=[]

for messsages in st.session_state['message_history']:
    with st.chat_message(messsages['role']):
        st.text(messsages['content'])

user_input=st.chat_input('Enter Here')

if user_input:
    with st.chat_message('user'):
        st.text(user_input)
    st.session_state['message_history'].append({'role':'user','content':user_input})

    response=app.invoke({'messages':[HumanMessage(content=user_input)]},config=user_config)['messages'][-1].content

    with st.chat_message('assistant'):
        st.text(response)

    st.session_state['message_history'].append({'role':'assistant','content':response})


