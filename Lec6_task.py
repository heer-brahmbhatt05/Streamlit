# sidebar-> name,division->dropdown
# 3 col-> 1 col-> details, 2 col -> analytics, 3 col-> graphs
# Details->t1,t2,t3,t4 marks, submit button -> print name,division and all marrks
# Analytics -> expander-> "show details"-> total and avg marks, if avg>20 then grade in succes, if avg>15 warning
# Graph -> 

import streamlit as st
import matplotlib as plt
name=st.sidebar.text_input("Enter your name:")
div=st.sidebar.selectbox("Enter Your division:",["A1","A2","A3"])
c1,c2,c3=st.columns(3)

with c1:
    st.title("Details")
    t1=st.number_input("T1 marks",0,25)
    t2=st.number_input("T2 marks",0,25)
    t3=st.number_input("T3 marks",0,25)
    t4=st.number_input("T4 marks",0,25)

    if(st.button("submit")):
        st.write("Name: ",name)
        st.write("Div:",div)
        st.write("T1 marks:",t1)
        st.write("T2 marks:",t2)
        st.write("T3 marks:",t3)
        st.write("T4 marks:",t4)

with c2:
    st.title("Analytics")
    with st.expander("Show Details"):
        sum=t1+t2+t3+t4
        st.write("Total Marks:",sum)
        avg=sum/4
        st.write("Avg marks:",avg)

        if (avg>20):
            st.success("Grade: A")
        elif(avg>15):
            st.warning("Grade: B")
        else:
            st.error("Grade: C")

with c3:
    st.title("Graphs")
    t=[t1,t2,t3,t4]
    st.line_chart(t)
