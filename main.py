import streamlit as st
import pandas as pd
from PIL import Image
import base64
from io import BytesIO
import requests
from datetime import datetime
import random

# Page configuration with custom theme
st.set_page_config(
    page_title="Kader Khan - The Legend of Indian Cinema",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for mind-blowing design
def local_css():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700;900&family=Poppins:wght@300;400;600;700&display=swap');
    
    :root {
        --primary-gold: #D4AF37;
        --deep-gold: #B8860B;
        --dark-bg: #0a0a0a;
        --card-bg: #1a1a1a;
        --text-light: #f0f0f0;
        --accent-red: #8B0000;
    }
    
    .main {
        background: linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 50%, #0a0a0a 100%);
        font-family: 'Poppins', sans-serif;
    }
    
    .title-container {
        background: linear-gradient(135deg, #D4AF37 0%, #B8860B 50%, #D4AF37 100%);
        padding: 3rem;
        border-radius: 20px;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 20px 60px rgba(212, 175, 55, 0.3);
        position: relative;
        overflow: hidden;
    }
    
    .title-container::before {
        content: "";
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 70%);
        animation: shimmer 3s infinite;
    }
    
    @keyframes shimmer {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    .main-title {
        font-family: 'Playfair Display', serif;
        font-size: 4rem;
        font-weight: 900;
        color: #0a0a0a;
        text-shadow: 2px 2px 4px rgba(255,255,255,0.3);
        margin: 0;
        position: relative;
        z-index: 1;
    }
    
    .subtitle {
        font-family: 'Poppins', sans-serif;
        font-size: 1.5rem;
        color: #1a1a1a;
        margin-top: 1rem;
        font-weight: 600;
        position: relative;
        z-index: 1;
    }
    
    .section-header {
        background: linear-gradient(90deg, #D4AF37, #B8860B);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-family: 'Playfair Display', serif;
        font-size: 2.5rem;
        font-weight: 700;
        margin: 2rem 0 1rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 3px solid #D4AF37;
    }
    
    .info-card {
        background: linear-gradient(145deg, #1a1a1a, #2a2a2a);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        border: 1px solid #D4AF37;
        box-shadow: 0 10px 30px rgba(0,0,0,0.5);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .info-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 20px 40px rgba(212, 175, 55, 0.2);
    }
    
    .movie-card {
        background: linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 100%);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        border-left: 5px solid #D4AF37;
        box-shadow: 0 8px 32px rgba(0,0,0,0.4);
        transition: all 0.3s ease;
    }
    
    .movie-card:hover {
        border-left: 5px solid #ff6b6b;
        transform: translateX(10px);
    }
    
    .timeline-item {
        position: relative;
        padding-left: 30px;
        margin-bottom: 2rem;
        border-left: 3px solid #D4AF37;
    }
    
    .timeline-item::before {
        content: "●";
        position: absolute;
        left: -12px;
        top: 0;
        color: #D4AF37;
        font-size: 1.5rem;
    }
    
    .stat-box {
        background: linear-gradient(135deg, #D4AF37, #B8860B);
        border-radius: 15px;
        padding: 1.5rem;
        text-align: center;
        color: #0a0a0a;
        font-weight: 700;
        box-shadow: 0 10px 30px rgba(212, 175, 55, 0.3);
    }
    
    .stat-number {
        font-size: 2.5rem;
        font-weight: 900;
        display: block;
    }
    
    .youtube-btn {
        background: linear-gradient(90deg, #FF0000, #CC0000);
        color: white;
        padding: 0.8rem 1.5rem;
        border-radius: 25px;
        text-decoration: none;
        font-weight: 600;
        display: inline-block;
        margin: 0.5rem;
        transition: all 0.3s ease;
        border: none;
        cursor: pointer;
    }
    
    .youtube-btn:hover {
        transform: scale(1.05);
        box-shadow: 0 5px 20px rgba(255,0,0,0.4);
    }
    
    .quote-box {
        background: linear-gradient(135deg, #2a2a2a, #1a1a1a);
        border-left: 5px solid #D4AF37;
        padding: 2rem;
        margin: 2rem 0;
        font-style: italic;
        font-size: 1.3rem;
        color: #f0f0f0;
        border-radius: 0 15px 15px 0;
        position: relative;
    }
    
    .quote-box::before {
        content: '"';
        font-size: 4rem;
        position: absolute;
        top: -10px;
        left: 10px;
        color: #D4AF37;
        opacity: 0.5;
    }
    
    .era-badge {
        display: inline-block;
        background: #D4AF37;
        color: #0a0a0a;
        padding: 0.3rem 1rem;
        border-radius: 20px;
        font-size: 0.9rem;
        font-weight: 600;
        margin-bottom: 1rem;
    }
    
    .collab-badge {
        display: inline-block;
        background: linear-gradient(90deg, #8B0000, #DC143C);
        color: white;
        padding: 0.3rem 1rem;
        border-radius: 20px;
        font-size: 0.8rem;
        margin: 0.2rem;
    }
    
    .film-counter {
        position: fixed;
        bottom: 20px;
        right: 20px;
        background: #D4AF37;
        color: #0a0a0a;
        padding: 1rem;
        border-radius: 50%;
        font-weight: 900;
        box-shadow: 0 5px 20px rgba(0,0,0,0.5);
        z-index: 1000;
    }
    
    ::-webkit-scrollbar {
        width: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: #0a0a0a;
    }
    
    ::-webkit-scrollbar-thumb {
        background: #D4AF37;
        border-radius: 5px;
    }
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
        background-color: #1a1a1a;
        padding: 1rem;
        border-radius: 10px;
    }
    
    .stTabs [data-baseweb="tab"] {
        color: #D4AF37 !important;
        font-weight: 600;
        font-size: 1.1rem;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #D4AF37 !important;
        color: #0a0a0a !important;
        border-radius: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

local_css()

# Title Section
st.markdown("""
<div class="title-container">
    <h1 class="main-title">KADER KHAN</h1>
    <p class="subtitle">The Legend of Indian Cinema | Actor • Writer • Comedian • Legend</p>
    <p style="color: #1a1a1a; font-size: 1rem; margin-top: 0.5rem;">1937 - 2018</p>
</div>
""", unsafe_allow_html=True)

# Quick Stats
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown("""
    <div class="stat-box">
        <span class="stat-number">450+</span>
        <span>Films as Actor</span>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="stat-box">
        <span class="stat-number">250+</span>
        <span>Films as Writer</span>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="stat-box">
        <span class="stat-number">40+</span>
        <span>Years in Cinema</span>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="stat-box">
        <span class="stat-number">3</span>
        <span>Filmfare Awards</span>
    </div>
    """, unsafe_allow_html=True)

# Navigation Tabs
tabs = st.tabs(["🏠 Biography", "🎬 Filmography", "🎭 Iconic Dialogues", "🎞️ Video Gallery", "🏆 Awards & Legacy"])

# TAB 1: BIOGRAPHY
with tabs[0]:
    st.markdown('<h2 class="section-header">The Life of a Legend</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        <div class="info-card">
        <h3 style="color: #D4AF37;">Early Life & Education</h3>
        <p style="color: #f0f0f0; line-height: 1.8;">
        Born on <strong>October 22, 1937</strong> in <strong>Kabul, Afghanistan</strong>, Kader Khan belonged to the Kakar tribe of Pashtuns. 
        His family immigrated to Mumbai in 1942 when he was just one year old, settling in the Kamathipura neighborhood.
        <br><br>
        Despite growing up in the slums, Khan was academically brilliant. He earned a <strong>Master's in Civil Engineering (M.Tech)</strong> 
        and a <strong>Master's Diploma in Engineering (MIE)</strong> from the Institution of Engineers (India). He even worked as a 
        <strong>Professor of Civil Engineering</strong> at M.H. Saboo Siddik College from 1970-1975!
        </p>
        </div>
        
        <div class="timeline-item">
        <h4 style="color: #D4AF37;">1973 - The Breakthrough</h4>
        <p style="color: #f0f0f0;">Dilip Kumar spotted him in a college play "Taash Ke Patey" and signed him for <em>Sagina</em> and <em>Bairaag</em>. 
        His official debut was <em>Daag: A Poem of Love</em> (1973).</p>
        </div>
        
        <div class="timeline-item">
        <h4 style="color: #D4AF37;">1974 - Writing Career Begins</h4>
        <p style="color: #f0f0f0;">Rajesh Khanna insisted on paying him ₹121,000 (a fortune then) to write dialogues for <em>Roti</em> (1974).</p>
        </div>
        
        <div class="timeline-item">
        <h4 style="color: #D4AF37;">1975-1990 - The Golden Era</h4>
        <p style="color: #f0f0f0;">Wrote iconic dialogues for <em>Sholay</em>, <em>Amar Akbar Anthony</em>, <em>Muqaddar Ka Sikandar</em>, 
        <em>Agneepath</em>, and acted in hundreds of films.</p>
        </div>
        
        <div class="timeline-item">
        <h4 style="color: #D4AF37;">1990-2000 - Comedy King</h4>
        <p style="color: #f0f0f0;">Dominated comedy with Govinda in <em>Coolie No. 1</em>, <em>Hero No. 1</em>, <em>Dulhe Raja</em>, 
        winning Filmfare for <em>Baap Numbri Beta Dus Numbri</em>.</p>
        </div>
        
        <div class="timeline-item">
        <h4 style="color: #D4AF37;">2018 - Final Curtain</h4>
        <p style="color: #f0f0f0;">Passed away in Toronto, Canada on December 31, 2018, at age 81, after battling Progressive Supranuclear Palsy.</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="info-card" style="text-align: center;">
        <h3 style="color: #D4AF37;">Personal Info</h3>
        <hr style="border-color: #D4AF37;">
        <p><strong style="color: #D4AF37;">Birth:</strong><br>Oct 22, 1937<br>Kabul, Afghanistan</p>
        <p><strong style="color: #D4AF37;">Death:</strong><br>Dec 31, 2018<br>Toronto, Canada</p>
        <p><strong style="color: #D4AF37;">Spouse:</strong><br>Azra Khan</p>
        <p><strong style="color: #D4AF37;">Children:</strong><br>Sarfaraz, Shahnawaz, Quddus</p>
        <p><strong style="color: #D4AF37;">Education:</strong><br>M.Tech Civil Engineering<br>MIE Diploma</p>
        <p><strong style="color: #D4AF37;">Languages:</strong><br>Urdu, Hindi, English, Pashto</p>
        </div>
        
        <div class="quote-box">
        "I write from my heart. Every dialogue must have a soul, a rhythm, and a purpose."
        <br><br>
        <span style="font-size: 0.9rem; color: #D4AF37;">- Kader Khan</span>
        </div>
        """, unsafe_allow_html=True)

# Movie database
movies_data = {
    "1970s - Early Career": [
        {
            "year": 1973,
            "title": "Daag: A Poem of Love",
            "role": "Prosecuting Attorney",
            "director": "Yash Chopra",
            "cast": "Rajesh Khanna, Sharmila Tagore",
            "plot": "A man accidentally kills his wife's attacker and is convicted of murder. Khan's debut as an actor.",
            "youtube": "https://www.youtube.com/results?search_query=Daag+1973+full+movie",
            "channel": "Shemaroo"
        },
        {
            "year": 1975,
            "title": "Sholay (Dialogue Writer)",
            "role": "Writer",
            "director": "Ramesh Sippy",
            "cast": "Amitabh Bachchan, Dharmendra, Sanjeev Kumar",
            "plot": "Epic dacoit drama. Khan wrote: 'Itna sannata kyu hai bhai?'",
            "youtube": "https://www.youtube.com/results?search_query=Sholay+full+movie+Shemaroo",
            "channel": "Shemaroo"
        },
        {
            "year": 1977,
            "title": "Amar Akbar Anthony (Dialogue Writer)",
            "role": "Writer",
            "director": "Manmohan Desai",
            "cast": "Amitabh Bachchan, Vinod Khanna, Rishi Kapoor",
            "plot": "Three brothers separated and raised in different religions reunite.",
            "youtube": "https://www.youtube.com/results?search_query=Amar+Akbar+Anthony+full+movie",
            "channel": "Shemaroo"
        },
        {
            "year": 1978,
            "title": "Muqaddar Ka Sikandar",
            "role": "Fakir Darvesh Baba",
            "director": "Prakash Mehra",
            "cast": "Amitabh Bachchan, Vinod Khanna, Rekha",
            "plot": "An orphan rises from poverty to become wealthy, sacrificing his love.",
            "youtube": "https://www.youtube.com/results?search_query=Muqaddar+Ka+Sikandar+full+movie",
            "channel": "Shemaroo"
        }
    ],
    "1980s - Rise to Fame": [
        {
            "year": 1980,
            "title": "Qurbani",
            "role": "Joe + Dialogue Writer",
            "director": "Feroz Khan",
            "cast": "Feroz Khan, Vinod Khanna, Zeenat Aman",
            "plot": "Two friends fall for the same woman while dealing with crime.",
            "youtube": "https://www.youtube.com/results?search_query=Qurbani+1980+full+movie+Ultra",
            "channel": "Ultra"
        },
        {
            "year": 1983,
            "title": "Coolie",
            "role": "Zafar Khan + Dialogue Writer",
            "director": "Manmohan Desai",
            "cast": "Amitabh Bachchan, Rishi Kapoor, Rati Agnihotri",
            "plot": "A coolie fights a mafia don who killed his family. Iconic dialogues.",
            "youtube": "https://www.youtube.com/results?search_query=Coolie+1983+full+movie+Shemaroo",
            "channel": "Shemaroo"
        },
        {
            "year": 1983,
            "title": "Himmatwala",
            "role": "Narayandas Gopaldas 'Munimji'",
            "director": "K. Raghavendra Rao",
            "cast": "Jeetendra, Sridevi",
            "plot": "A man returns to his village to avenge his father's death. Comic villain role.",
            "youtube": "https://www.youtube.com/results?search_query=Himmatwala+1983+full+movie+Pen+Movies",
            "channel": "Pen Movies"
        },
        {
            "year": 1984,
            "title": "Sharaabi (Dialogue Writer)",
            "role": "Writer",
            "director": "Prakash Mehra",
            "cast": "Amitabh Bachchan, Jaya Prada, Pran",
            "plot": "An alcoholic son of a rich man finds redemption through love.",
            "youtube": "https://www.youtube.com/results?search_query=Sharaabi+1984+full+movie",
            "channel": "Shemaroo"
        },
        {
            "year": 1988,
            "title": "Khoon Bhari Maang",
            "role": "Heeralal",
            "director": "Rakesh Roshan",
            "cast": "Rekha, Kabir Bedi, Sonu Walia",
            "plot": "A widow thrown to crocodiles returns for revenge. Khan played the villain.",
            "youtube": "https://www.youtube.com/results?search_query=Khoon+Bhari+Maang+full+movie",
            "channel": "Amazon Prime/Shemaroo"
        }
    ],
    "1990s - Comedy King": [
        {
            "year": 1990,
            "title": "Agneepath (Dialogue Writer)",
            "role": "Writer",
            "director": "Mukul Anand",
            "cast": "Amitabh Bachchan, Mithun Chakraborty, Madhavi",
            "plot": "A man's father is murdered by a drug lord; he seeks revenge.",
            "youtube": "https://www.youtube.com/results?search_query=Agneepath+1990+full+movie",
            "channel": "Amazon Prime/Netflix"
        },
        {
            "year": 1990,
            "title": "Baap Numbri Beta Dus Numbri",
            "role": "Raman",
            "director": "Aziz Sejawal",
            "cast": "Kader Khan, Shakti Kapoor, Jackie Shroff",
            "plot": "Father-son duo are con artists. Won Filmfare Best Comedian Award!",
            "youtube": "https://www.youtube.com/results?search_query=Baap+Numbri+Beta+Dus+Numbri+full+movie",
            "channel": "Shemaroo"
        },
        {
            "year": 1990,
            "title": "Hum",
            "role": "General Chittori Pratap Sinha",
            "director": "Mukul Anand",
            "cast": "Amitabh Bachchan, Rajinikanth, Govinda, Kimi Katkar",
            "plot": "A dock worker fights a criminal who terrorizes his family.",
            "youtube": "https://www.youtube.com/results?search_query=Hum+1991+full+movie",
            "channel": "Shemaroo"
        },
        {
            "year": 1993,
            "title": "Aankhen",
            "role": "Actor",
            "director": "David Dhawan",
            "cast": "Govinda, Chunky Pandey, Raj Babbar",
            "plot": "Two good-for-nothing guys become heroes by foiling a bank robbery.",
            "youtube": "https://www.youtube.com/results?search_query=Aankhen+1993+full+movie",
            "channel": "Amazon Prime"
        },
        {
            "year": 1995,
            "title": "Coolie No. 1",
            "role": "Hoshiyar Chand",
            "director": "David Dhawan",
            "cast": "Govinda, Karisma Kapoor, Sadashiv Amrapurkar",
            "plot": "A porter poses as a rich man to marry a wealthy girl's daughter. SUPER HIT!",
            "youtube": "https://www.youtube.com/results?search_query=Coolie+No+1+1995+full+movie+Govinda",
            "channel": "Shemaroo/ZEE5"
        },
        {
            "year": 1995,
            "title": "Taqdeerwala",
            "role": "Yamraj",
            "director": "K. Murali Mohana Rao",
            "cast": "Venkatesh, Raveena Tandon",
            "plot": "A man accidentally takes the Book of Fate from Yamraj (God of Death).",
            "youtube": "https://www.youtube.com/results?search_query=Taqdeerwala+1995+full+movie",
            "channel": "Shemaroo"
        },
        {
            "year": 1997,
            "title": "Hero No. 1",
            "role": "Dhanraj",
            "director": "David Dhawan",
            "cast": "Govinda, Karisma Kapoor, Paresh Rawal",
            "plot": "A rich man poses as a servant to win his love. SUPER HIT!",
            "youtube": "https://www.youtube.com/results?search_query=Hero+No+1+1997+full+movie",
            "channel": "Shemaroo/ZEE5"
        },
        {
            "year": 1997,
            "title": "Judwaa (Dialogue Writer/Actor)",
            "role": "Writer + Actor",
            "director": "David Dhawan",
            "cast": "Salman Khan, Karisma Kapoor, Rambha",
            "plot": "Separated twins with reflex connections reunite to fight a smuggler.",
            "youtube": "https://www.youtube.com/results?search_query=Judwaa+1997+full+movie",
            "channel": "Amazon Prime"
        },
        {
            "year": 1998,
            "title": "Dulhe Raja",
            "role": "K.K. Singhania",
            "director": "Harmesh Malhotra",
            "cast": "Govinda, Raveena Tandon, Kader Khan",
            "plot": "A hotel owner clashes with a dhaba owner who refuses to sell land. HIT!",
            "youtube": "https://www.youtube.com/results?search_query=Dulhe+Raja+1998+full+movie",
            "channel": "Shemaroo"
        },
        {
            "year": 1999,
            "title": "Haseena Maan Jaayegi",
            "role": "Seth Amirchand",
            "director": "David Dhawan",
            "cast": "Govinda, Sanjay Dutt, Karisma Kapoor, Pooja Batra",
            "plot": "Two freeloading brothers create chaos. Khan played the frustrated father.",
            "youtube": "https://www.youtube.com/results?search_query=Haseena+Maan+Jaayegi+1999+full+movie",
            "channel": "ZEE5/Shemaroo"
        }
    ],
    "2000s - Later Years": [
        {
            "year": 2000,
            "title": "Joru Ka Ghulam",
            "role": "Dyaneshwarprasad Pitamber",
            "director": "Shakeel Noorani",
            "cast": "Govinda, Twinkle Khanna, Kader Khan",
            "plot": "A rich man refuses to marry his daughters until his son marries first.",
            "youtube": "https://www.youtube.com/results?search_query=Joru+Ka+Ghulam+2000+full+movie",
            "channel": "Shemaroo"
        },
        {
            "year": 2004,
            "title": "Mujhse Shaadi Karogi",
            "role": "Mr. O.B. Duggal",
            "director": "David Dhawan",
            "cast": "Salman Khan, Akshay Kumar, Priyanka Chopra",
            "plot": "A man with anger issues falls for his neighbor.",
            "youtube": "https://www.youtube.com/results?search_query=Mujhse+Shaadi+Karogi+full+movie",
            "channel": "Amazon Prime/Netflix"
        },
        {
            "year": 2006,
            "title": "Family: Ties of Blood",
            "role": "Kalim Khan",
            "director": "Rajkumar Santoshi",
            "cast": "Amitabh Bachchan, Akshay Kumar, Bhoomika Chawla",
            "plot": "A criminal family kidnaps a man's son, leading to gang war.",
            "youtube": "https://www.youtube.com/results?search_query=Family+Ties+of+Blood+2006+full+movie",
            "channel": "Amazon Prime"
        },
        {
            "year": 2015,
            "title": "Tevar",
            "role": "Supporting Role",
            "director": "Amit Sharma",
            "cast": "Arjun Kapoor, Sonakshi Sinha, Manoj Bajpayee",
            "plot": "A kabaddi player protects a girl from a dangerous goon. Final film.",
            "youtube": "https://www.youtube.com/results?search_query=Tevar+2015+full+movie",
            "channel": "Amazon Prime"
        }
    ]
}

# TAB 2: FILMOGRAPHY
with tabs[1]:
    st.markdown('<h2 class="section-header">Complete Filmography</h2>', unsafe_allow_html=True)
    
    era = st.selectbox("Select Era:", ["All Eras", "1970s - Early Career", "1980s - Rise to Fame", 
                                        "1990s - Comedy King", "2000s - Later Years"])
    
    if era == "All Eras":
        eras_to_show = list(movies_data.keys())
    else:
        eras_to_show = [era]
    
    for selected_era in eras_to_show:
        st.markdown(f'<div class="era-badge">{selected_era}</div>', unsafe_allow_html=True)
        
        for movie in movies_data[selected_era]:
            with st.expander(f"🎬 {movie['year']} - {movie['title']}"):
                st.markdown(f"""
                <div class="movie-card">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                <h3 style="color: #D4AF37; margin: 0;">{movie['title']}</h3>
                <span style="background: #D4AF37; color: #0a0a0a; padding: 0.3rem 1rem; border-radius: 20px; font-weight: 600;">{movie['year']}</span>
                </div>
                <p><strong style="color: #D4AF37;">Role:</strong> {movie['role']}</p>
                <p><strong style="color: #D4AF37;">Director:</strong> {movie['director']}</p>
                <p><strong style="color: #D4AF37;">Cast:</strong> {movie['cast']}</p>
                <p style="color: #f0f0f0; line-height: 1.6;">{movie['plot']}</p>
                <div style="margin-top: 1rem;">
                <a href="{movie['youtube']}" target="_blank" class="youtube-btn">▶ Watch on YouTube ({movie['channel']})</a>
                </div>
                </div>
                """, unsafe_allow_html=True)

# TAB 3: ICONIC DIALOGUES
with tabs[2]:
    st.markdown('<h2 class="section-header">Legendary Dialogues</h2>', unsafe_allow_html=True)
    
    dialogues = [
        {
            "movie": "Agneepath (1990)",
            "dialogue": "Vijay Dinanath Chauhan, poora naam. Baap ka naam Dinanath Chauhan. Maa ka naam Suhasini Chauhan. Gaon Mandwa...",
            "actor": "Amitabh Bachchan",
            "context": "The iconic introduction scene",
            "youtube": "https://www.youtube.com/results?search_query=Agneepath+Vijay+Dinanath+Chauhan+dialogue"
        },
        {
            "movie": "Sholay (1975)",
            "dialogue": "Itna sannata kyu hai bhai?",
            "actor": "A.K. Hangal",
            "context": "Famous line when village is attacked",
            "youtube": "https://www.youtube.com/results?search_query=Sholay+itna+sannata+kyu+hai+bhai"
        },
        {
            "movie": "Coolie (1983)",
            "dialogue": "Mai albela, mai albela... mera naam Iqbal!",
            "actor": "Amitabh Bachchan",
            "context": "The coolie's proud introduction",
            "youtube": "https://www.youtube.com/results?search_query=Coolie+mai+albela+dialogue+Amitabh"
        },
        {
            "movie": "Coolie No. 1 (1995)",
            "dialogue": "Main toh raste se jaa raha tha, bhel puri kha raha tha...",
            "actor": "Govinda",
            "context": "Hilarious introduction",
            "youtube": "https://www.youtube.com/results?search_query=Coolie+No+1+Govinda+dialogue+bhel+puri"
        },
        {
            "movie": "Taqdeerwala (1995)",
            "dialogue": "Yamraj hoon main!",
            "actor": "Kader Khan",
            "context": "Playing God of Death",
            "youtube": "https://www.youtube.com/results?search_query=Taqdeerwala+Yamraj+comedy+Kader+Khan"
        }
    ]
    
    for dialogue in dialogues:
        col1, col2 = st.columns([3, 1])
        with col1:
            st.markdown(f"""
            <div class="quote-box" style="margin: 1rem 0;">
            <h4 style="color: #D4AF37; margin-bottom: 0.5rem;">{dialogue['movie']}</h4>
            <p style="font-size: 1.2rem; color: #ffffff; margin: 1rem 0;">"{dialogue['dialogue']}"</p>
            <p style="font-size: 0.9rem; color: #D4AF37;">— {dialogue['actor']}</p>
            <p style="font-size: 0.8rem; color: #aaaaaa; margin-top: 0.5rem;">{dialogue['context']}</p>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown(f"""
            <a href="{dialogue['youtube']}" target="_blank" class="youtube-btn" style="margin-top: 2rem;">
            ▶ Watch Scene
            </a>
            """, unsafe_allow_html=True)

# TAB 4: VIDEO GALLERY
with tabs[3]:
    st.markdown('<h2 class="section-header">Video Gallery & YouTube Links</h2>', unsafe_allow_html=True)
    
    video_categories = st.selectbox("Select Video Category:", [
        "Full Movies",
        "Comedy Scenes",
        "Iconic Dialogues",
        "Interviews & Documentaries"
    ])
    
    if video_categories == "Full Movies":
        st.markdown("### 🎬 Complete Movies Available on YouTube")
        
        movie_links = [
            ("Coolie No. 1 (1995)", "https://www.youtube.com/results?search_query=Coolie+No+1+1995+full+movie+Shemaroo", "Shemaroo"),
            ("Hero No. 1 (1997)", "https://www.youtube.com/results?search_query=Hero+No+1+1997+full+movie+Shemaroo", "Shemaroo"),
            ("Dulhe Raja (1998)", "https://www.youtube.com/results?search_query=Dulhe+Raja+1998+full+movie", "Shemaroo"),
            ("Baap Numbri Beta Dus Numbri (1990)", "https://www.youtube.com/results?search_query=Baap+Numbri+Beta+Dus+Numbri+full+movie", "Shemaroo"),
            ("Himmatwala (1983)", "https://www.youtube.com/results?search_query=Himmatwala+1983+full+movie", "Pen Movies"),
            ("Coolie (1983)", "https://www.youtube.com/results?search_query=Coolie+1983+full+movie+Shemaroo", "Shemaroo"),
            ("Aankhen (1993)", "https://www.youtube.com/results?search_query=Aankhen+1993+full+movie", "Ultra"),
            ("Taqdeerwala (1995)", "https://www.youtube.com/results?search_query=Taqdeerwala+1995+full+movie", "Shemaroo"),
            ("Hum (1991)", "https://www.youtube.com/results?search_query=Hum+1991+full+movie", "Shemaroo"),
            ("Muqaddar Ka Sikandar (1978)", "https://www.youtube.com/results?search_query=Muqaddar+Ka+Sikandar+full+movie", "Shemaroo"),
        ]
        
        for title, link, channel in movie_links:
            col1, col2 = st.columns([3, 1])
            with col1:
                st.markdown(f"""
                <div style="background: #1a1a1a; padding: 1rem; border-radius: 10px; border-left: 4px solid #D4AF37;">
                <h4 style="color: #D4AF37; margin: 0;">{title}</h4>
                <span style="background: #D4AF37; color: #0a0a0a; padding: 0.2rem 0.8rem; border-radius: 15px; font-size: 0.8rem;">{channel}</span>
                </div>
                """, unsafe_allow_html=True)
            with col2:
                st.markdown(f"""
                <a href="{link}" target="_blank" style="text-decoration: none;">
                <div style="background: linear-gradient(90deg, #FF0000, #CC0000); color: white; padding: 0.8rem; border-radius: 10px; text-align: center; font-weight: 600;">
                ▶ Watch Now
                </div>
                </a>
                """, unsafe_allow_html=True)
    
    elif video_categories == "Comedy Scenes":
        comedy_scenes = [
            ("Kader Khan & Govinda - Best Comedy Compilation", "https://www.youtube.com/results?search_query=Kader+Khan+Govinda+best+comedy+scenes"),
            ("Kader Khan & Shakti Kapoor Comedy", "https://www.youtube.com/results?search_query=Kader+Khan+Shakti+Kapoor+comedy+scenes"),
            ("Coolie No. 1 - Comedy Scenes", "https://www.youtube.com/results?search_query=Coolie+No+1+Govinda+comedy+scenes"),
            ("Hero No. 1 - Comedy Scenes", "https://www.youtube.com/results?search_query=Hero+No+1+Govinda+Kader+Khan+comedy"),
            ("Dulhe Raja - Comedy Scenes", "https://www.youtube.com/results?search_query=Dulhe+Raja+Govinda+Kader+Khan+comedy"),
        ]
        
        for title, link in comedy_scenes:
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #1a1a1a, #2a2a2a); padding: 1rem; margin: 0.5rem 0; border-radius: 10px; display: flex; justify-content: space-between; align-items: center;">
            <span style="color: #f0f0f0; font-weight: 600;">{title}</span>
            <a href="{link}" target="_blank" class="youtube-btn" style="margin: 0;">▶ Watch</a>
            </div>
            """, unsafe_allow_html=True)

# TAB 5: AWARDS & LEGACY
with tabs[4]:
    st.markdown('<h2 class="section-header">Awards, Recognition & Legacy</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        <div class="info-card">
        <h3 style="color: #D4AF37; border-bottom: 2px solid #D4AF37; padding-bottom: 0.5rem;">🏆 Filmfare Awards</h3>
        
        <div style="margin: 1rem 0; padding: 1rem; background: linear-gradient(135deg, #2a2a2a, #1a1a1a); border-radius: 10px; border-left: 4px solid gold;">
        <h4 style="color: gold; margin: 0;">Best Dialogue - 1982</h4>
        <p style="color: #f0f0f0; margin: 0.5rem 0;"><strong>Meri Aawaz Suno</strong> (1981)</p>
        </div>
        
        <div style="margin: 1rem 0; padding: 1rem; background: linear-gradient(135deg, #2a2a2a, #1a1a1a); border-radius: 10px; border-left: 4px solid gold;">
        <h4 style="color: gold; margin: 0;">Best Dialogue - 1993</h4>
        <p style="color: #f0f0f0; margin: 0.5rem 0;"><strong>Angaar</strong> (1992)</p>
        </div>
        
        <div style="margin: 1rem 0; padding: 1rem; background: linear-gradient(135deg, #2a2a2a, #1a1a1a); border-radius: 10px; border-left: 4px solid gold;">
        <h4 style="color: gold; margin: 0;">Best Comedian - 1991</h4>
        <p style="color: #f0f0f0; margin: 0.5rem 0;"><strong>Baap Numbri Beta Dus Numbri</strong> (1990)</p>
        </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="stat-box" style="margin-bottom: 1rem;">
        <span class="stat-number">3</span>
        <span>Won</span>
        </div>
        
        <div class="stat-box" style="margin-bottom: 1rem; background: linear-gradient(135deg, #C0C0C0, #808080);">
        <span class="stat-number">9</span>
        <span>Nominations</span>
        </div>
        
        <div class="stat-box" style="background: linear-gradient(135deg, #CD7F32, #8B4513);">
        <span class="stat-number">40+</span>
        <span>Years Active</span>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="info-card" style="margin-top: 2rem;">
    <h3 style="color: #D4AF37; text-align: center; font-size: 2rem;">🌟 The Legacy Lives On</h3>
    <p style="color: #f0f0f0; text-align: center; line-height: 1.8;">
    Kader Khan was not just an actor or writer - he was an institution that shaped Indian cinema for 4 decades.<br>
    His 450+ films as actor and 250+ films as writer created a legacy that continues to inspire generations.
    </p>
    </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("""
<div style="background: linear-gradient(135deg, #1a1a1a, #2a2a2a); padding: 2rem; margin-top: 3rem; border-radius: 15px; text-align: center; border: 2px solid #D4AF37;">
<h3 style="color: #D4AF37; margin-bottom: 1rem;">🙏 Remembering the Legend</h3>
<p style="color: #f0f0f0; font-size: 1.1rem;">
Kader Khan (1937-2018) - An institution that shaped Indian cinema.<br>
450+ films as actor | 250+ films as writer | 42 years of excellence
</p>
</div>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.markdown("""
<div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #1a1a1a, #2a2a2a); border-radius: 15px; border: 2px solid #D4AF37;">
<h3 style="color: #D4AF37;">🎬 Kader Khan</h3>
<p style="color: #f0f0f0; font-size: 0.9rem;">The Complete Tribute</p>
</div>
""", unsafe_allow_html=True)

# Movie Recommender
st.sidebar.markdown("<h4 style='color: #D4AF37; margin-top: 2rem;'>🎲 Movie Recommender</h4>", unsafe_allow_html=True)
if st.sidebar.button("Recommend a Movie"):
    all_movies = []
    for era_movies in movies_data.values():
        all_movies.extend(era_movies)
    recommended = random.choice(all_movies)
    st.sidebar.success(f"🎬 {recommended['title']} ({recommended['year']})")

# Search
st.sidebar.markdown("<h4 style='color: #D4AF37; margin-top: 2rem;'>🔍 Search Movies</h4>", unsafe_allow_html=True)
search_query = st.sidebar.text_input("Enter movie name...")
if search_query:
    st.sidebar.markdown(f"[🔎 Search '{search_query}' on YouTube](https://www.youtube.com/results?search_query={search_query}+Kader+Khan+full+movie)")