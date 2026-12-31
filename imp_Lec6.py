# st.sidebar
# st.sidebar.title("..")
# st.columns(no. of columns)
# st.expander("..")
# st.file_uploader("..",type=["jpg","png",".."])
# st.download_button("..",data="..",file="..txt")
# st.success("....")
# st.warning("..")
# st.error("..")

# Progress bar
# import time
# st.progress(0)
# time.sleep(0.05)

# Spinner
# st.spinner("...")

# GRAPH
# import matplotlib
# p=plt.plot(x,y)
# st.pyplot(p)
# st.line_chart(y)


import streamlit as st

st.sidebar.title("Hii")
name=st.sidebar.text_input("Enter name")



