import streamlit as st
import random
from pathlib import Path

# Page config
st.set_page_config(
    page_title="🌟 Multiplication Helper",
    page_icon="✨",
    layout="centered"
)

# Define 4 color schemes - more vibrant and child-friendly
color_schemes = {
    'Christmas': {
        'primary': '#c41e3a',
        'secondary': '#165b33',
        'emoji': '🎄',
        'name': 'Christmas Magic'
    },
    'Ocean': {
        'primary': '#006994',
        'secondary': '#1e3a8a',
        'emoji': '🌊',
        'name': 'Ocean Adventure'
    },
    'Sunset': {
        'primary': '#f97316',
        'secondary': '#dc2626',
        'emoji': '🌅',
        'name': 'Sunset Dreams'
    },
    'Purple Dream': {
        'primary': '#9333ea',
        'secondary': '#ec4899',
        'emoji': '💜',
        'name': 'Purple Magic'
    }
}

# Initialize session state
if 'current_scheme' not in st.session_state:
    st.session_state.current_scheme = random.choice(list(color_schemes.keys()))

if 'last_number' not in st.session_state:
    st.session_state.last_number = None

# Custom CSS - More child-friendly design
def apply_custom_css(scheme_name):
    scheme = color_schemes[scheme_name]
    primary = scheme['primary']
    secondary = scheme['secondary']

    css = f"""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@400;600;700&display=swap');

        /* Main app styling */
        .stApp {{
            background: linear-gradient(135deg, {primary} 0%, {secondary} 100%);
            font-family: 'Fredoka', sans-serif;
        }}

        /* Hide default Streamlit elements */
        #MainMenu {{visibility: hidden;}}
        footer {{visibility: hidden;}}
        header {{visibility: hidden;}}

        /* Container styling */
        .block-container {{
            padding-top: 2rem;
            max-width: 700px;
        }}

        /* Custom title */
        .main-title {{
            font-family: 'Fredoka', sans-serif;
            font-size: 3em;
            font-weight: 700;
            color: white;
            text-align: center;
            text-shadow: 3px 3px 6px rgba(0, 0, 0, 0.3);
            margin-bottom: 30px;
            animation: bounce 1s ease;
        }}

        @keyframes bounce {{
            0%, 100% {{ transform: translateY(0); }}
            50% {{ transform: translateY(-10px); }}
        }}

        /* White input box container */
        .input-box {{
            background: white;
            padding: 40px;
            border-radius: 25px;
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3);
            margin-bottom: 30px;
        }}

        /* Custom label text */
        .input-label {{
            font-size: 1.8em;
            font-weight: 700;
            color: {primary};
            font-family: 'Fredoka', sans-serif;
            margin-bottom: 20px;
            text-align: center;
        }}

        /* Hide streamlit number input label */
        .stNumberInput label {{
            display: none !important;
        }}

        /* Make number input wrapper transparent */
        .stNumberInput {{
            background: transparent !important;
        }}

        .stNumberInput > div {{
            background: transparent !important;
        }}

        .stNumberInput > div > div {{
            background: transparent !important;
        }}

        .stNumberInput [data-baseweb="base-input"] {{
            background: white !important;
        }}

        /* Input field styling */
        .stNumberInput input {{
            font-size: 3em !important;
            text-align: center !important;
            border: 5px solid {primary} !important;
            border-radius: 20px !important;
            font-weight: 700 !important;
            padding: 20px !important;
            font-family: 'Fredoka', sans-serif !important;
            box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2) !important;
            background: white !important;
        }}

        /* Button styling */
        .stButton > button {{
            width: 100%;
            padding: 25px;
            font-size: 1.8em;
            background: linear-gradient(135deg, {primary} 0%, {secondary} 100%);
            color: white;
            border: none;
            border-radius: 20px;
            font-weight: 700;
            transition: all 0.3s;
            font-family: 'Fredoka', sans-serif;
            box-shadow: 0 8px 20px rgba(0, 0, 0, 0.3);
            margin-top: 20px;
        }}

        .stButton > button:hover {{
            transform: scale(1.05) translateY(-3px);
            box-shadow: 0 12px 30px rgba(0, 0, 0, 0.4);
        }}

        /* Results container */
        .results-box {{
            background: white;
            padding: 40px;
            border-radius: 25px;
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3);
        }}

        .results-title {{
            color: {primary};
            text-align: center;
            font-size: 2.5em;
            font-weight: 700;
            margin-bottom: 30px;
            font-family: 'Fredoka', sans-serif;
        }}

        /* Multiplication items */
        .mult-item {{
            background: linear-gradient(135deg, {primary} 0%, {secondary} 100%);
            color: white;
            padding: 20px;
            border-radius: 15px;
            text-align: center;
            font-size: 1.8em;
            font-weight: 700;
            margin: 12px 0;
            box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
            transition: all 0.3s;
            font-family: 'Fredoka', sans-serif;
        }}

        .mult-item:hover {{
            transform: scale(1.05);
            box-shadow: 0 8px 20px rgba(0, 0, 0, 0.3);
        }}

        /* Theme badge */
        .theme-badge {{
            text-align: center;
            color: white;
            font-size: 1.5em;
            margin-top: 30px;
            font-weight: 600;
            text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.3);
            font-family: 'Fredoka', sans-serif;
        }}
    </style>
    """
    return css

# Apply CSS
st.markdown(apply_custom_css(st.session_state.current_scheme), unsafe_allow_html=True)

# Get current scheme info
current_scheme = color_schemes[st.session_state.current_scheme]

# Title with emoji
st.markdown(f"""
    <div class="main-title">
        ✨ Multiplication Helper {current_scheme['emoji']}
    </div>
""", unsafe_allow_html=True)

# Display a fun emoji mascot
st.markdown(f"""
    <div style="text-align: center; font-size: 5em; margin: 20px 0;">
        🦊
    </div>
""", unsafe_allow_html=True)

# WHITE INPUT BOX
st.markdown('<div class="input-box">', unsafe_allow_html=True)

# Label
st.markdown('<div class="input-label">🎯 Choose your number (1-12):</div>', unsafe_allow_html=True)

# Number input
number = st.number_input(
    "Number",
    min_value=1,
    max_value=12,
    value=2,
    step=1,
    key='number_input',
    label_visibility='collapsed'
)

# Button
show_button = st.button("🚀 Show My Multiplication Table!", use_container_width=True)

st.markdown('</div>', unsafe_allow_html=True)

# Check if number changed or button clicked
if show_button or (st.session_state.last_number != number and st.session_state.last_number is not None):
    # Change color scheme randomly
    st.session_state.current_scheme = random.choice(list(color_schemes.keys()))
    st.session_state.last_number = number
    st.rerun()

# Update last number
st.session_state.last_number = number

# WHITE RESULTS BOX
st.markdown('<div class="results-box">', unsafe_allow_html=True)
st.markdown(f'<div class="results-title">Multiplication Table for {number} 🎉</div>', unsafe_allow_html=True)

# Create two columns for the multiplication results
col1, col2 = st.columns(2)

for i in range(1, 11):
    result = number * i
    mult_text = f"{number} × {i} = {result}"

    # Alternate between columns
    if i % 2 == 1:
        with col1:
            st.markdown(f'<div class="mult-item">{mult_text}</div>', unsafe_allow_html=True)
    else:
        with col2:
            st.markdown(f'<div class="mult-item">{mult_text}</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# Theme badge at the bottom
st.markdown(f"""
    <div class="theme-badge">
        {current_scheme['emoji']} Current Theme: {current_scheme['name']} {current_scheme['emoji']}
    </div>
""", unsafe_allow_html=True)
