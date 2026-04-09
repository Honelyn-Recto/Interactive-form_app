import streamlit as st
import re

st.set_page_config(page_title="Register", page_icon="✦", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:ital,wght@0,300;0,400;0,600;1,300&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background: #ffffff; color: #111111; }
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 3rem 2rem 4rem; max-width: 680px; }

.hero { text-align: center; padding: 3rem 0 2.5rem; border-bottom: 1px solid #e0e0e0; margin-bottom: 2.5rem; }
.hero-eyebrow { font-size: 11px; letter-spacing: 0.2em; text-transform: uppercase; color: #ff8c00; margin-bottom: 1rem; }
.hero-title { font-family: 'Fraunces', serif; font-size: 48px; font-weight: 300; line-height: 1.1; color: #111111; margin: 0 0 0.75rem; }
.hero-title em { font-style: italic; color: #ff8c00; }
.hero-sub { font-size: 15px; color: #555555; font-weight: 300; }

.section-label { font-size: 10px; letter-spacing: 0.18em; text-transform: uppercase; color: #ff8c00; margin: 2rem 0 1rem; display: flex; align-items: center; gap: 12px; }
.section-label::after { content: ''; flex: 1; height: 1px; background: #e0e0e0; }

.stTextInput > div > div > input,
.stTextArea > div > div > textarea,
.stSelectbox > div > div > div {
    background: #f9f9f9 !important; border: 1px solid #dddddd !important;
    border-radius: 4px !important; color: #111111 !important;
    font-family: 'DM Sans', sans-serif !important; font-size: 14px !important;
    transition: border-color 0.2s !important;
}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: #ff8c00 !important;
    box-shadow: 0 0 0 2px rgba(255,140,0,0.12) !important;
}

.stTextInput label, .stTextArea label, .stSelectbox label,
.stSlider label, .stMultiSelect label, .stRadio label, .stCheckbox label {
    font-size: 12px !important; font-weight: 500 !important;
    letter-spacing: 0.05em !important; color: #333333 !important;
    text-transform: uppercase !important;
}

.stSlider > div > div > div > div { background: #ff8c00 !important; }
.stSlider > div > div > div { background: #dddddd !important; }

.stRadio > div { gap: 0 !important; }
.stRadio > div > label, .stCheckbox > label {
    padding: 10px 14px !important; border: 1px solid #dddddd !important;
    border-radius: 4px !important; margin-bottom: 6px !important;
    transition: border-color 0.2s, background 0.2s !important;
    color: #111111 !important; font-size: 14px !important;
    text-transform: none !important; letter-spacing: 0 !important; font-weight: 400 !important;
}
.stRadio > div > label:hover, .stCheckbox > label:hover {
    border-color: #ff8c00 !important; background: #fff5e6 !important;
}

.stMultiSelect > div > div { background: #f9f9f9 !important; border: 1px solid #dddddd !important; border-radius: 4px !important; }
.stMultiSelect span[data-baseweb="tag"] { background: rgba(255,140,0,0.12) !important; border: 1px solid rgba(255,140,0,0.4) !important; color: #cc6f00 !important; border-radius: 2px !important; }

.stProgress > div > div > div > div { background: linear-gradient(90deg, #ff8c00, #ffb347) !important; border-radius: 2px !important; }
.stProgress > div > div { background: #e0e0e0 !important; border-radius: 2px !important; height: 3px !important; }

.stButton > button {
    width: 100% !important; background: #ff8c00 !important; color: #ffffff !important;
    border: none !important; border-radius: 4px !important; padding: 14px 24px !important;
    font-family: 'DM Sans', sans-serif !important; font-size: 13px !important;
    font-weight: 600 !important; letter-spacing: 0.12em !important;
    text-transform: uppercase !important; transition: all 0.2s !important; margin-top: 1rem !important;
}
.stButton > button:hover { background: #e07b00 !important; transform: translateY(-1px) !important; }

.stSuccess { background: #f0faf0 !important; border: 1px solid #a3d9a3 !important; border-radius: 4px !important; color: #2d7a2d !important; }
.stError { background: #fff0f0 !important; border: 1px solid #f5a3a3 !important; border-radius: 4px !important; color: #c0392b !important; }
.stInfo { background: #fff8ee !important; border: 1px solid #ffd199 !important; border-radius: 4px !important; color: #b36a00 !important; }
.stCaption { color: #888888 !important; font-size: 12px !important; }
hr { border-color: #e0e0e0 !important; margin: 2rem 0 !important; }

.success-card { background: #fff8ee; border: 1px solid #ffd199; border-radius: 8px; padding: 2rem; margin-top: 1.5rem; }
.success-card h3 { font-family: 'Fraunces', serif; font-weight: 300; font-size: 24px; color: #cc6f00; margin: 0 0 1.5rem; }
.detail-row { display: flex; justify-content: space-between; padding: 10px 0; border-bottom: 1px solid #ffe5b4; font-size: 13px; }
.detail-label { color: #999999; text-transform: uppercase; letter-spacing: 0.08em; font-size: 11px; }
.detail-value { color: #111111; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <p class="hero-eyebrow">✦ New member</p>
  <h1 class="hero-title">Create your<br><em>profile</em></h1>
  <p class="hero-sub">Join our community of makers and builders.</p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="section-label">Personal info</div>', unsafe_allow_html=True)
col1, col2 = st.columns(2)
with col1:
    fname = st.text_input("First name *", placeholder="Jane")
with col2:
    lname = st.text_input("Last name *", placeholder="Smith")
email = st.text_input("Email address *", placeholder="jane@example.com")
age = st.slider("Age", min_value=16, max_value=80, value=25)

st.markdown('<div class="section-label">Preferences</div>', unsafe_allow_html=True)
level = st.selectbox("Experience level", ["", "Beginner", "Intermediate", "Advanced", "Expert"], index=0)
interests = st.multiselect("Interests", ["Web dev", "Data science", "Machine learning", "Mobile", "DevOps", "Design", "Security"], placeholder="Select all that apply...")

st.markdown('<div class="section-label">How did you find us?</div>', unsafe_allow_html=True)
source = st.radio("Source", ["Search engine", "Social media", "Friend or colleague", "Other"], label_visibility="collapsed")

st.markdown('<div class="section-label">A little about you</div>', unsafe_allow_html=True)
bio = st.text_area("Short bio", placeholder="Tell us what you're working on...", max_chars=200)
st.caption(f"{len(bio)} / 200 characters")
terms = st.checkbox("I agree to the terms and conditions *")
newsletter = st.checkbox("Subscribe to the newsletter")

def is_valid_email(e):
    return bool(re.match(r"^[^\s@]+@[^\s@]+\.[^\s@]+$", e))

filled = sum([bool(fname), bool(lname), is_valid_email(email), terms])
st.markdown("<br>", unsafe_allow_html=True)
st.progress(filled / 4, text=f"**{filled} of 4** required fields complete")

if st.button("Complete Registration →"):
    errors = []
    if not fname: errors.append("First name is required.")
    if not lname: errors.append("Last name is required.")
    if not is_valid_email(email): errors.append("Enter a valid email address.")
    if not terms: errors.append("You must agree to the terms and conditions.")

    if errors:
        for err in errors:
            st.error(err)
    else:
        rows = [
            ("Name", f"{fname} {lname}"),
            ("Email", email),
            ("Age", str(age)),
            ("Level", level or "Not specified"),
            ("Interests", ", ".join(interests) if interests else "None"),
            ("Referred by", source),
        ]
        rows_html = "".join(
            f'<div class="detail-row"><span class="detail-label">{k}</span><span class="detail-value">{v}</span></div>'
            for k, v in rows
        )
        if bio:
            rows_html += f'<div class="detail-row" style="flex-direction:column;gap:6px"><span class="detail-label">Bio</span><span class="detail-value" style="color:#555555;font-size:13px">{bio}</span></div>'

        st.markdown(f"""
        <div class="success-card">
          <h3>Welcome, {fname}. ✦</h3>
          {rows_html}
        </div>
        """, unsafe_allow_html=True)

        if newsletter:
            st.info("You've been added to our newsletter.")