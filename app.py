import streamlit as st
import datetime
import time
import base64
from gtts import gTTS

# --- அடிப்படை வடிவமைப்பு ---
st.set_page_config(page_title="GANG BOYS 🥷", page_icon="🥷", layout="centered")

# பாஸ்வேர்டு விவரங்கள்
ADMIN_PASS = "admintest@123"
MEMBER_PASS = "membertest@123"

# டேட்டா ஸ்டோரேஜ்
if 'income' not in st.session_state: st.session_state.income = 0.0
if 'expense' not in st.session_state: st.session_state.expense = 0.0
if 'news' not in st.session_state: st.session_state.news = "குழு உறுப்பினர்களுக்கு வணக்கம்!"

# --- குரல் வாழ்த்து செயல்பாடு ---
def speak_birthday_wish(name):
    wish_text = f"Happy Birthday {name}! இனிய பிறந்தநாள் வாழ்த்துக்கள் {name}!"
    tts = gTTS(text=wish_text, lang='ta')
    tts.save("wish.mp3")
    with open("wish.mp3", "rb") as f:
        data = f.read()
        b64 = base64.b64encode(data).decode()
        md = f"""
            <audio autoplay="true">
            <source src="data:audio/mp3;base64,{b64}" type="audio/mp3">
            </audio>
            """
        st.markdown(md, unsafe_allow_html=True)

# --- 1. லாகின் பக்கம் ---
def login_page():
    st.markdown("<h1 style='text-align: center; color: #FFD700;'>GANG BOYS 🥷</h1>", unsafe_allow_html=True)
    
    with st.container():
        name = st.text_input("பெயர்", placeholder="உங்கள் பெயர்...")
        dob = st.text_input("பிறந்தநாள் (DD-MM)", placeholder="உதாரணமாக: 12-01")
        pwd = st.text_input("பாஸ்வேர்டு", type="password")
        
        if st.button("உள்நுழை", use_container_width=True):
            if pwd == ADMIN_PASS or pwd == MEMBER_PASS:
                st.session_state.logged_in = True
                st.session_state.user_name = name
                st.session_state.is_admin = (pwd == ADMIN_PASS)
                
                # இன்று பிறந்தநாளா என சரிபார்த்தல்
                today = datetime.datetime.now().strftime("%d-%m")
                if dob == today:
                    st.session_state.is_birthday = True
                else:
                    st.session_state.is_birthday = False
                st.rerun()
            else:
                st.error("தவறான பாஸ்வேர்டு! மீண்டும் முயற்சிக்கவும்.")

# --- 2. பிறந்தநாள் சிறப்பு திரை ---
def birthday_special_screen(name):
    st.balloons() # பலூன்கள் பறக்கும்
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown(f"<h1 style='text-align: center; color: #FFD700;'>🎂 ஸ்பெஷல் டே 🎂</h1>", unsafe_allow_html=True)
    st.markdown(f"<h2 style='text-align: center;'>வாழ்த்துகளைக் கேட்டு மகிழுங்கள்!</h2>", unsafe_allow_html=True)
    
    st.write("---")
    
    # பட்டனை அழுத்தினால் மட்டுமே உள்ளே அனுமதி
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button(f"🎁 {name} - இதைத் தொடவும் 🎁", use_container_width=True):
            speak_birthday_wish(name) # குரல் வாழ்த்து ஒலிக்கும்
            st.success(f"இனிய பிறந்தநாள் வாழ்த்துக்கள் {name}! 🎉")
            time.sleep(5) # ஆடியோ ஓட நேரம்
            st.session_state.is_birthday = False # மெயின் பக்கத்திற்கு அனுமதி
            st.rerun()

# --- 3. முகப்புப் பக்கம் ---
def main_dashboard():
    st.sidebar.title("🥷 GB PANEL")
    st.title(f"வணக்கம் {st.session_state.user_name}! 👋")
    
    st.info(f"📢 அறிவிப்பு: {st.session_state.news}")
    
    col1, col2 = st.columns(2)
    with col1:
        bal = st.session_state.income - st.session_state.expense
        st.metric("கையிருப்பு", f"₹{bal}")
    
    with col2:
        st.write("💰 **நிதியை மாற்ற:**")
        amt = st.number_input("தொகை", min_value=0.0)
        if st.button("வரவு (+)", use_container_width=True):
            st.session_state.income += amt
            st.rerun()

    if st.session_state.is_admin:
        st.divider()
        st.subheader("🛡️ தலைவர் அறை")
        msg = st.text_input("புதிய அறிவிப்பு")
        if st.button("அறிவிப்பை வெளியிடு"):
            st.session_state.news = msg
            st.rerun()

# --- ஆப் கண்ட்ரோல் ---
if 'logged_in' not in st.session_state:
    login_page()
elif st.session_state.get('is_birthday', False):
    birthday_special_screen(st.session_state.user_name)
else:
    main_dashboard()
