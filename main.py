import streamlit as st
import pandas as pd
import openai
import os
import time

from dotenv import load_dotenv

# load .env variables
load_dotenv()

# OpenAI config
openai_organization = os.getenv('OPEN_AI_ORG')
openai_api_key = os.getenv('OPEN_AI_API_KEY')

# Set Streamlit Page config
st.set_page_config('Valuation Assistant', 'ram-emoji')

# Build Streamlit sidebar
st.sidebar.title('System')
system_textarea = st.sidebar.text_area('System Description', height=500, max_chars=500)

st.sidebar.subheader('Settings')
temperature_slider = st.sidebar.slider(
    'Temperature Slider', 0.0, 1.0, 0.0,0.1,"%.1f"
)
max_tokens_slider = st.sidebar.slider(
    'Max Tokens Slider', 0, 2048, 256*5, 256
)
# Build Streamlit main area
status_bar = st.empty()
st.title('Import Data')

upload_file = st.file_uploader(label="Upload Data File", type=['xlsx'])
if upload_file is not None:
    dataframe = pd.read_excel(upload_file)
    dataframe
    df_json = dataframe.to_json()
    st.subheader("JSON:")
    st.code(df_json)

st.title("Prompt")
message_textarea = st.text_area("User Message","", 200,max_tokens_slider,'message',label_visibility='Hidden')
run_prompt_button = st.button("Run Prompt")

response_container = st.container()

# Actions
if run_prompt_button:
    with st.spinner("Processing..."):
        Completion = openai.ChatCompletion.create(
            model = 'gpt-3.5-turbo',
            message=[
                {'role':'system','content':system_textarea},
                {'role': 'user', 'content': df_json},
                {'role': 'user', 'content': message_textarea}
            ],
            temperature = temperature_slider,
            max_tokens = max_tokens_slider
        )

        result = Completion.choices[0].message['content']
        if result != '':
            response_container.write(result)
            response_container.code(Completion)
            st.balloons()
            status_bar.success("Operation was Successful")
        else:
            status_bar.error("Operation was not Successful")

    time.sleep(3)
    status_bar.empty()