import streamlit as st

# --- PAGE SETUP ---
st.set_page_config(page_title="Lily Garden", page_icon="🌸", layout="wide")

# --- STYLE ---
st.markdown("""
    <style>
    .stApp {
        background-color: #ffffff;
    }
    .lily-flower {
        font-size: 40px;
        display: inline-block;
        margin: 5px;
        animation: grow 1.5s ease-out;
    }
    @keyframes grow {
        0% { transform: scale(0); }
        100% { transform: scale(1); }
    }
    .letter-text {
        font-family: 'Georgia', serif;
        font-size: 1.1rem;
        color: #333;
        line-height: 1.8;
        background: #fffafa;
        padding: 40px;
        border-radius: 10px;
        border-left: 5px solid #ffb6c1;
        margin-top: 30px;
    }
    h1, h3 {
        color: #ff85a2 !important;
        font-family: 'Trebuchet MS', sans-serif;
    }
    .stButton>button {
        border-radius: 5px;
        background-color: #ffdae0;
        color: #b33a5d;
        border: none;
        padding: 10px 20px;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

# --- STATE ---
if 'lily_count' not in st.session_state:
    st.session_state.lily_count = 0

# --- SIDEBAR (THE HELLO KITTY IMAGE) ---
with st.sidebar:
    try:
        st.image("hk.jfif", use_container_width=True)
    except:
        st.write("🌸")
    st.write("---")
    st.write("**From Karachi to Multan.**")
    st.write("Counting 3 months quietly. ❤️")

# --- MAIN INTERFACE ---
st.title("For the one in Multan 🌸")

col1, col2 = st.columns([2, 3])

with col1:
    st.subheader("Your Garden")
    st.write("I built this simple garden for you to grow while things feel heavy. Plant a lily for every moment that matters.")
    
    if st.button("Plant a Lily"):
        st.session_state.lily_count += 1

    st.write(f"### Lilies Planted: {st.session_state.lily_count}")
    
    # Threshold for the letter
    if st.session_state.lily_count < 10:
        st.info(f"Keep planting... {10 - st.session_state.lily_count} more until the garden is full.")

# --- THE VISUAL GARDEN AREA ---
with col2:
    # This creates a visual "meadow" where emojis appear based on count
    st.write("### The Meadow")
    garden_html = '<div style="background-color: #f9f9f9; padding: 20px; border-radius: 15px; min-height: 200px; border: 1px solid #eee;">'
    for _ in range(st.session_state.lily_count):
        garden_html += '<span class="lily-flower">🌸</span>'
    garden_html += '</div>'
    
    st.markdown(garden_html, unsafe_allow_html=True)

# --- THE LETTER (Unlocks at 10 Lilies) ---
if st.session_state.lily_count >= 10:
    st.divider()
    st.markdown("""
    <div class="letter-text">
                DEAR SUMAIYA,
    I don’t really know how to put everything I feel into perfect words, but I still want to try because you matter to me more than I can explain normally.<br><br>
    I miss you a lot. Not just in the quiet moments, but in the random parts of the day when something happens and my first thought is still to tell you about it. Being in Karachi while you’re in Multan makes everything feel a little incomplete, like there’s always a part of the day that feels like it’s missing you.<br><br>
    I know you’ve been going through a lot lately, and even if I can’t be there physically, I want you to know I see it. I see how much you’re dealing with, and I genuinely hope you get through it with strength. I hope things slowly start becoming easier for you, even on the days when it feels like too much.<br><br>
    I keep thinking about the time we spent together. When we ate at <b>Hot N Spicy</b>, it wasn’t just food, it was everything around it. Sitting together, talking, laughing, just feeling like life wasn’t so heavy for a while.<br><br>
    And then later, those moments with <b>Ayan</b> after Hot N Spicy became part of our routine too. Even something as simple as that time together feels important now because it was time spent with you.<br><br>
    I still remember the <b>laughter outside the barber building</b> too. Small moments like that shouldn’t mean much, but somehow they stay in my head like they happened yesterday. And our <b>study sessions in the library</b>, sitting there together, trying to focus but still ending up talking or smiling, I miss that more than I expected to.<br><br>
    Three months feels long right now, but I’m still counting it quietly. I don’t just miss you, I appreciate you. Your presence, your energy, and even the way you handle things when life gets heavy.<br><br>
    I hope you’re taking care of yourself, even on the difficult days. I’ll be here, rooting for you from here, and waiting for the time we can sit together again and not have distance between us.
                YOUR NUMBER ONE FAN,
                WAHAB.
    </div>
    """, unsafe_allow_html=True)
    
    st.balloons()