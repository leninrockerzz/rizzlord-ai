import streamlit as st
import os
import shutil
from services.rizz_generator import generate_rizz, generate_interest_rizz
from services.cringe_filter import anti_cringe
from services.vision import extract_text
from services.mood_detector import detect_mood

st.set_page_config(page_title="Rizzlord AI", page_icon="👑", layout="centered")

# Custom CSS for Pro UI (Dark Theme with Gradients and Glassmorphism)
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
        color: #ffffff;
    }
    .main-title {
        font-size: 3.5rem;
        font-weight: 800;
        background: -webkit-linear-gradient(#f12711, #f5af19);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 0px;
    }
    .sub-title {
        text-align: center;
        font-size: 1.2rem;
        color: #d1d5db;
        margin-bottom: 2rem;
    }
    .stTextInput>div>div>input {
        background-color: rgba(255, 255, 255, 0.1);
        color: white;
        border-radius: 10px;
        border: 1px solid rgba(255,255,255,0.2);
    }
    .stTextArea>div>div>textarea {
        background-color: rgba(255, 255, 255, 0.1);
        color: white;
        border-radius: 10px;
        border: 1px solid rgba(255,255,255,0.2);
    }
    .stButton>button {
        width: 100%;
        border-radius: 20px;
        background: linear-gradient(90deg, #ff416c, #ff4b2b);
        color: white;
        font-weight: bold;
        border: none;
        transition: transform 0.2s;
    }
    .stButton>button:hover {
        transform: scale(1.02);
        color: white;
        border: none;
    }
    .rizz-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        padding: 20px;
        border-radius: 15px;
        border: 1px solid rgba(255,255,255,0.1);
        margin-top: 20px;
        color: white;
    }
    .mood-badge {
        display: inline-block;
        padding: 5px 12px;
        border-radius: 20px;
        background: linear-gradient(45deg, #11998e, #38ef7d);
        font-size: 0.9em;
        font-weight: bold;
        margin-bottom: 15px;
        color: white;
    }
    hr {
        border-top: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    /* Make active tab text color pop */
    .stTabs [data-baseweb="tab-list"] button[aria-selected="true"] {
        color: #ff4b2b !important;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("<div class='main-title'>Rizzlord AI 👑</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>Your personal AI wingman. Never send a dry text again.</div>", unsafe_allow_html=True)

tab1, tab2, tab3 = st.tabs(["💬 Text Chat", "📸 Screenshot Rizz", "🎯 Interest Rizz"])

with tab1:
    st.markdown("### Context Setup")
    col1, col2 = st.columns(2)
    with col1:
        user_personality = st.text_input("Your vibe", placeholder="e.g., funny but shy", value="funny but shy")
    with col2:
        crush_personality = st.text_input("Their vibe", placeholder="e.g., dry texter", value="dry texter")
    
    st.markdown("### The Message")
    message = st.text_area("What did they say?", placeholder="Paste the message here...")
    
    if st.button("Generate Rizz ✨", key="text_rizz"):
        if not message.strip():
            st.error("Please enter a message first!")
        else:
            with st.spinner("Analyzing mood and crafting the perfect reply..."):
                try:
                    mood = detect_mood(message)
                    rizz_draft = generate_rizz(user_personality, crush_personality, message, mood)
                    final_rizz = anti_cringe(rizz_draft)
                    
                    st.markdown(f"""
                    <div class="rizz-card">
                        <div class="mood-badge">Detected Mood: {mood}</div>
                        <h4 style="color:white; margin-bottom:10px;">The Play:</h4>
                        <p style="white-space: pre-wrap; font-size: 1.1em; color:#f8f9fa;">{final_rizz}</p>
                    </div>
                    """, unsafe_allow_html=True)
                except Exception as e:
                    st.error(f"Failed to generate: {str(e)}")

with tab2:
    st.markdown("### Let me see what we're working with")
    uploaded_file = st.file_uploader("Upload a screenshot of the chat", type=['jpg', 'jpeg', 'png'])
    
    user_p2 = st.text_input("Your vibe (optional)", placeholder="funny", value="funny", key="up2")
    crush_p2 = st.text_input("Their vibe (optional)", placeholder="dry", value="dry", key="cp2")
    
    if st.button("Analyze Screenshot 📸", key="img_rizz"):
        if not uploaded_file:
            st.error("Please upload a screenshot first!")
        else:
            with st.spinner("Reading texts and cooking up rizz..."):
                try:
                    # Save temp file
                    path = f"temp_{uploaded_file.name}"
                    with open(path, "wb") as buffer:
                        shutil.copyfileobj(uploaded_file, buffer)
                    
                    # Process
                    text = extract_text(path)
                    
                    st.info(f"**Extracted Text:** {text}")
                    
                    if not text.strip():
                        st.warning("Couldn't read any text from the image.")
                    else:
                        mood = detect_mood(text)
                        rizz_draft = generate_rizz(user_p2, crush_p2, text, mood)
                        final_rizz = anti_cringe(rizz_draft)
                        
                        st.markdown(f"""
                        <div class="rizz-card">
                            <div class="mood-badge">Detected Mood: {mood}</div>
                            <h4 style="color:white; margin-bottom:10px;">The Play:</h4>
                            <p style="white-space: pre-wrap; font-size: 1.1em; color:#f8f9fa;">{final_rizz}</p>
                        </div>
                        """, unsafe_allow_html=True)
                        
                    # Cleanup
                    if os.path.exists(path):
                        os.remove(path)
                        
                except Exception as e:
                    st.error(f"Failed to process screenshot: {str(e)}")

with tab3:
    st.markdown("### Generate an opener based on their vibe!")
    u_personality = st.text_input("Your vibe", placeholder="e.g., confident and chill", value="confident", key="up3")
    crush_interest = st.text_input("What are they into?", placeholder="e.g., anime, gym, coffee, dogs...", value="gym", key="ci3")
    crush_mood = st.selectbox("What's their mood right now?", ["Happy", "Bored", "Sad", "Stressed", "Mysterious", "Neutral"], key="cm3")
    
    if st.button("Generate Cold Rizz 🧊✨", key="interest_rizz"):
        if not crush_interest.strip():
            st.error("Please enter what they are into!")
        else:
            with st.spinner("Cooking up the perfect opener..."):
                try:
                    rizz_draft = generate_interest_rizz(u_personality, crush_interest, crush_mood)
                    final_rizz = anti_cringe(rizz_draft)
                    
                    st.markdown(f"""
                    <div class="rizz-card">
                        <div class="mood-badge">Mood: {crush_mood} | Interest: {crush_interest}</div>
                        <h4 style="color:white; margin-bottom:10px;">The Play:</h4>
                        <p style="white-space: pre-wrap; font-size: 1.1em; color:#f8f9fa;">{final_rizz}</p>
                    </div>
                    """, unsafe_allow_html=True)
                except Exception as e:
                    st.error(f"Failed to generate: {str(e)}")

st.markdown("<br><hr><center><small style='color: #d1d5db;'>Powered by NVIDIA Llama-4 Maverick & Rizzlord AI</small></center>", unsafe_allow_html=True)
