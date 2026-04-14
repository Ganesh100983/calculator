import streamlit as st
import requests

st.title('Calculator')

a = st.number_input('First number', value=0.0)
b = st.number_input('Second number', value=0.0)
operation = st.selectbox('Operation', ['add', 'subtract', 'multiply', 'divide'])

if st.button('Calculate'):
    try:
        response = requests.get('http://localhost:5000/calculate', params={'a': a, 'b': b, 'op': operation})
        response.raise_for_status()
        result = response.json().get('result')
        st.success(f'Result: {result}')
    except requests.exceptions.RequestException as e:
        st.error(f'Error: {e}')
