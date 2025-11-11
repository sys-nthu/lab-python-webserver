import streamlit as st
import random

st.title('🎉 Hello, Streamlit!')

st.write('This is a super fun Streamlit app!')

if st.button('Give me a lucky number!'):
    st.balloons()
    st.success(f'Your lucky number is: {random.randint(1, 100)}')
else:
    st.info('Click the button above to get your lucky number!')
