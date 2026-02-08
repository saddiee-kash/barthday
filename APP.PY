import streamlit as st
import time

# 1. Custom CSS for that "Creative" look
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(to right, #ffecd2 0%, #fcb69f 100%);
    }
    .main-title {
        font-family: 'Trebuchet MS', sans-serif;
        color: #d35400;
        text-align: center;
        font-size: 45px;
    }
    </style>
    """, unsafe_allow_html=True)

# 2. The Website Content
st.markdown('<h1 class="main-title">Happy Birthday, Cousin! 🎂</h1>', unsafe_allow_html=True)

st.write("### Execute Birthday Protocol?")

if st.button("RUN CODE 🚀"):
    # A little "hacker/engineering" flair
    with st.status("Initializing surprise...", expanded=True) as status:
        st.write("Loading memories...")
        time.sleep(1)
        st.write("Optimizing birthday wishes...")
        time.sleep(1)
        st.write("Finalizing confetti deployment...")
        time.sleep(1)
        status.update(label="System Ready!", state="complete", expanded=False)

    st.balloons() # This is the magic "creative" part!
    
    st.success("Success! You are officially 1 year older (and cooler).")
    
    st.markdown("""
    ### 💌 A Note for You:
    "Wishing you a year where your code never breaks and your 
    viva questions are always easy! Have the best day ever."
    """)

else:
    st.info("Awaiting user input to begin celebrations.")