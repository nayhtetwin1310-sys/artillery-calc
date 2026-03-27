import streamlit as st
from datetime import datetime, date, timedelta
import base64

# Page Setup
st.set_page_config(page_title="Artillery Service Calc Pro", page_icon="🎖️", layout="wide")

# --- Background Image Logic ---
def set_bg_hack(main_bg):
    st.markdown(
        f"""
        <style>
        .stApp {{
            background: linear-gradient(rgba(255, 255, 255, 0.4), rgba(255, 255, 255, 0.4)), url("data:image/png;base64,{main_bg}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

bg_image = "logo.jpg.jpg" 
try:
    with open(bg_image, "rb") as image_file:
        encoded_string = base64.b64encode(image_file.read()).decode()
    set_bg_hack(encoded_string)
except:
    st.markdown("""<style>.stApp { background: #f0f2f6; }</style>""", unsafe_allow_html=True)

# CSS for Enhanced UI
st.markdown("""
    <style>
    .header-container { background-color: #003366; padding: 25px; border-radius: 15px; text-align: center; color: white; border: 5px solid #FFD700; margin-bottom: 20px; }
    .header-container h1 { font-size: 3.5rem !important; }
    
    .result-table { width: 100%; border-collapse: collapse; background-color: white; border: 4px solid black; }
    .result-table th { background-color: #FFD700; padding: 15px; font-size: 1.8rem; border: 2px solid black; }
    .result-table td { padding: 15px; font-size: 1.8rem; font-weight: bold; border: 2px solid black; text-align: center; }
    .row-label { background-color: #f1f1f1; color: #003366; }
    .row-value { color: #D32F2F; }

    .total-card { background-color: #CCFF00; padding: 30px; border: 5px solid #000; text-align: center; border-radius: 20px; margin-top: 15px; }
    .total-card h1 { font-size: 5rem !important; color: red; font-weight: 900; }
    
    .remark-box { background-color: #ffffff; border-left: 10px solid #003366; padding: 15px; margin-top: 15px; font-size: 1.5rem; font-weight: bold; }
    
    .stRadio label, .stSelectbox label, .stDateInput label { font-size: 1.4rem !important; font-weight: bold; }
    </style>
    """, unsafe_allow_html=True)

# --- Header ---
st.markdown("""<div class="header-container"><h1>အမြောက်တပ်ဖွဲ့ ညွှန်ကြားရေးမှူးရုံး</h1><p style='font-size: 1.5rem;'>စစ်မှုထမ်းသက် တွက်ချက်ခြင်းစနစ်</p></div>""", unsafe_allow_html=True)

col1, col2 = st.columns([1, 1.5])

with col1:
    st.markdown("### 📝 အချက်အလက်များ")
    rank_type = st.radio("အဆင့်အတန်း:", ["အရာရှိ", "အခြားအဆင့်"], horizontal=True)
    
    dob = st.date_input("မွေးသက္ကရာဇ်", value=date(1997, 9, 13), format="DD/MM/YYYY")
    enlist_dt = st.date_input("တပ်ဝင်ရက်", value=date(2015, 3, 5), format="DD/MM/YYYY")
    
    training_days = 0
    eighteen_bday = dob.replace(year=dob.year + 18)
    boy_days = (eighteen_bday - enlist_dt).days if enlist_dt < eighteen_bday else 0

    if rank_type == "အရာရှိ":
        course = st.selectbox("အရာရှိသင်တန်းအမျိုးအစား:", 
                            ["စစ်တက္ကသိုလ် (DSA)", "နည်းပညာတက္ကသိုလ် (DSTA)", "ဗိုလ်လောင်းသင်တန်း (OTS/အလုပ်သင်)", 
                             "ဆေးတက္ကသိုလ် (DSMA)", "သူနာပြုတက္ကသိုလ်", "အရပ်သားမှ ဗိုလ်လောင်း"])
        
        # Training Bonus Calculation (သင်တန်းကာလ ၅၀% ယူသော ဖော်မြူလာ)
        if "DSA" in course or "DSTA" in course or "DSMA" in course:
            training_days = int((48 * 30.44) / 2) # ၄ နှစ်သင်တန်း၏ တစ်ဝက်
        elif "OTS" in course:
            training_days = int((12 * 30.44) / 2) # ၁ နှစ်သင်တန်း၏ တစ်ဝက်
        
        base_dt = st.date_input("ပြန်တမ်းဝင်ရက်", value=date(2019, 12, 19), format="DD/MM/YYYY")
        remark_text = f"🛡️ **အရာရှိ:** လူငယ်လုပ်သက် ({boy_days}) ရက် နှင့် သင်တန်းကာလ ({training_days}) ရက်မှာ မရေတွက်ရက် (ခံစားခွင့်) ဖြစ်သည်။"
    
    else:
        group = st.selectbox("အခြားအဆင့် အုပ်စု:", ["(က/ခ) အုပ်စု", "(ဂ) အုပ်စု"])
        if group == "(က/ခ) အုပ်စု":
            base_dt = enlist_dt
            remark_text = f"🎖️ **(က/ခ) အုပ်စု:** လူငယ်လုပ်သက် ({boy_days}) ရက်မှာ မရေတွက်ရက် ဖြစ်သည်။"
        else:
            base_dt = max(enlist_dt, eighteen_bday)
            boy_days = 0
            remark_text = "🎖️ **(ဂ) အုပ်စု:** ၁၈ နှစ်ပြည့်ပြီးမှ ဝင်ရောက်သူဖြစ်၍ လူငယ်လုပ်သက်မရှိပါ။"

    forfeit = st.number_input("နုတ်ပယ်ရက် (ရှိလျှင်)", min_value=0, value=0)
    calc_to = st.date_input("တွက်ချက်မည့်ရက်", value=date.today(), format="DD/MM/YYYY")

with col2:
    def add_yrs(d, y):
        try: return d.replace(year=d.year + y)
        except: return d + (date(d.year + y, 1, 1) - date(d.year, 1, 1))

    # Calculate Milestones
    m10 = add_yrs(base_dt, 10) + timedelta(days=forfeit) - timedelta(days=training_days)
    m15 = add_yrs(base_dt, 15) + timedelta(days=forfeit) - timedelta(days=training_days)
    m20 = add_yrs(base_dt, 20) + timedelta(days=forfeit) - timedelta(days=training_days)

    st.markdown(f"""
        <table class="result-table">
            <thead><tr><th>သတ်မှတ်ချက်</th><th>ပြည့်မြောက်မည့်ရက်စွဲ</th></tr></thead>
            <tbody>
                <tr><td class="row-label">(၁၀) နှစ်ပြည့်</td><td class="row-value">{m10.strftime('%d/%m/%Y')}</td></tr>
                <tr><td class="row-label">(၁၅) နှစ်ပြည့်</td><td class="row-value">{m15.strftime('%d/%m/%Y')}</td></tr>
                <tr><td class="row-label">(၂၀) နှစ်ပြည့်</td><td class="row-value">{m20.strftime('%d/%m/%Y')}</td></tr>
            </tbody>
        </table>
    """, unsafe_allow_html=True)

    total_days = (calc_to - base_dt).days + training_days - forfeit
    if total_days < 0: total_days = 0
    yy, mm, dd = total_days // 365, (total_days % 365) // 30, (total_days % 365) % 30

    st.markdown(f"""
        <div class="total-card">
            <h2>ယနေ့အထိ စစ်မှုထမ်းသက် စုစုပေါင်း</h2>
            <h1>{yy} နှစ်၊ {mm} လ၊ {dd} ရက်</h1>
        </div>
        <div class="remark-box">{remark_text}</div>
    """, unsafe_allow_html=True)

st.caption("Developed for Artillery Unit | Service Logic Pro Applied")