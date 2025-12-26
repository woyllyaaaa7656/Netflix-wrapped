import streamlit as st
import pandas as pd
import time

# -------------------- LOADING DATA --------------------
dat = pd.read_csv("C:/Users/mohit/OneDrive/Desktop/Netflix/Netdata.csv")
dat['watch_date'] = pd.to_datetime(dat['watch_date'], dayfirst=True, errors='coerce')
dat['subscription_start_date'] = pd.to_datetime(dat['subscription_start_date'], dayfirst=True, errors='coerce')

dat25 = dat[dat['watch_date'].dt.year == 2025].copy()
dat25user = dat25[dat25['user_id'] == 'user_04863'].drop_duplicates('session_id')

dat25user['completed'] = dat25user['progress_percentage'] >= 90


# -------------------- BACKEND --------------------
def gen_wrapp(df):
    totmins = df['watch_duration_minutes'].sum()
    tothrs = int(totmins / 60)

    maxxc = df['content_type'].value_counts().idxmax()

    movies = df[df['content_type'] == 'Movie']
    series = df[df['content_type'] == 'TV Series']
    doc = df[df['content_type'] == 'Documentary']

    mostm = movies.groupby('title')['watch_duration_minutes'].sum().sort_values(ascending=False).head(5)
    mosts = series.groupby('title')['watch_duration_minutes'].sum().sort_values(ascending=False).head(5)
    mostd = doc.groupby('title')['watch_duration_minutes'].sum().sort_values(ascending=False).head(5)

    gen = df['genre_primary'].value_counts()

    name = df['first_name'].iloc[0]

    mostl = dat25user['language'].value_counts()
    topl = mostl.idxmax()
    topc = mostl.max()

    return {
        "name": name,
        "Total_hours": tothrs,
        "Top_content_type": maxxc,
        "Top_movies": list(mostm.index),
        "Top_Series": list(mosts.index),
        "Top_Documentary": list(mostd.index),
        "genre_counts": gen.to_dict(),
        "Top_lang":topl,
        "Top_lang_count":int(topc)
    }
    


wrapped = gen_wrapp(dat25user)

# -------------------- GLOBAL STYLES --------------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(180deg,#0f0f14,#000000);
    color: white;
}

@keyframes fadeUp {
    from { opacity:0; transform:translateY(20px); }
    to { opacity:1; transform:translateY(0); }
}

@keyframes waveUp {
    from { opacity:0; transform:translateY(18px); }
    to { opacity:1; transform:translateY(0); }
}

.card {
    background: rgba(255,255,255,0.08);
    padding: 26px;
    border-radius: 22px;
    text-align: center;
    min-height: 160px;
    display: flex;
    flex-direction: column;
    justify-content: center;
}

.card-animate {
    animation: fadeUp 0.8s ease-out forwards;
}

.small-card {
    background: rgba(255,255,255,0.06);
    padding: 14px;
    border-radius: 16px;
    text-align: center;
    min-height: 90px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.wave-card {
    animation: waveUp 0.6s ease-out forwards;
    opacity: 0;
}
</style>
""", unsafe_allow_html=True)

# -------------------- HEADER --------------------
st.markdown(
    f"<h1 style='font-size:60px'>{wrapped['name']}'s Netflix Wrapped</h1>",
    unsafe_allow_html=True
)

with st.spinner("Rewinding your year..."):
    time.sleep(2)

# -------------------- KPI CARDS --------------------
col1, col2 = st.columns(2)

# TOTAL HOURS COUNTER
with col1:
    placeholder = st.empty()
    for i in range(wrapped['Total_hours'] + 1):
        placeholder.markdown(f"""
        <div class="card card-animate">
            <h3>Total Time Watched</h3>
            <h1>{i} hours</h1>
        </div>
        """, unsafe_allow_html=True)
        time.sleep(0.08)

# FAV CONTENT TYPING
with col2:
    fav = st.empty()
    typed = ""
    for ch in wrapped['Top_content_type']:
        typed += ch
        fav.markdown(f"""
        <div class="card card-animate">
            <h3>Favourite Content</h3>
            <h1>{typed}</h1>
        </div>
        """, unsafe_allow_html=True)
        time.sleep(0.1)

# -------------------- TOP MOVIES --------------------
st.markdown("<h2 style='margin-top:40px'>Your Top Movies</h2>", unsafe_allow_html=True)
cols = st.columns(len(wrapped['Top_movies']))

for i, (col, title) in enumerate(zip(cols, wrapped['Top_movies'])):
    with col:
        st.markdown(f"""
        <div class="small-card wave-card" style="animation-delay:{i*0.6}s">
            <p>{title}</p>
        </div>
        """, unsafe_allow_html=True)

time.sleep(3.25)

# -------------------- TOP SERIES --------------------
st.markdown("<h2 style='margin-top:40px'>Your Top Series</h2>", unsafe_allow_html=True)
cols = st.columns(len(wrapped['Top_Series']))

for i, (col, title) in enumerate(zip(cols, wrapped['Top_Series'])):
    with col:
        st.markdown(f"""
        <div class="small-card wave-card" style="animation-delay:{i*0.75}s">
            <p>{title}</p>
        </div>
        """, unsafe_allow_html=True)

time.sleep(2)

# -------------------- TOP DOCUMENTARIES --------------------
st.markdown("<h2 style='margin-top:40px'>Your Top Documentaries</h2>", unsafe_allow_html=True)
cols = st.columns(len(wrapped['Top_Documentary']))

for i, (col, title) in enumerate(zip(cols, wrapped['Top_Documentary'])):
    with col:
        st.markdown(f"""
        <div class="small-card wave-card" style="animation-delay:{i*0.75}s">
            <p>{title}</p>
        </div>
        """, unsafe_allow_html=True)


# -------------------- GENRE BARS --------------------
st.markdown("""
<style>
@keyframes growBar {
    from {
        width: 0%;
    }
    to {
        width: var(--target-width);
    }
}

.genre-bar {
    margin-top: 14px;
}

.genre-label {
    display: flex;
    justify-content: space-between;
    font-size: 17px;
    margin-bottom: 6px;
}

.bar-bg {
    width: 100%;
    height: 12px;
    background: rgba(255,255,255,0.15);
    border-radius: 20px;
    overflow: hidden;
}

.bar-fill {
    height: 100%;
    background: linear-gradient(90deg, #e50914, #ff6a00);
    border-radius: 20px;
    width: 0%;
    animation: growBar 1.8s ease-out forwards;
}
</style>
""", unsafe_allow_html=True)

topgenre = sorted(wrapped['genre_counts'].items(), key=lambda x: x[1], reverse=True)[:5]
total = sum(g[1] for g in topgenre)

st.markdown("""
<h2 style="margin-top:40px;">Your Genre DNA</h2>
<p style="opacity:0.75;">What Defined Your Watch Taste</p>
""", unsafe_allow_html=True)

for genre, count in topgenre:
    percent = int((count / total) * 100)

    st.markdown(f"""
    <div class="genre-bar">
        <div class="genre-label">
            <span>{genre}</span>
            <span>{percent}%</span>
        </div>
        <div class="bar-bg">
            <div class="bar-fill" style="--target-width:{percent}%;"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    time.sleep(0.15)  
#----------------------------Most watched Language--------------------------------------------------------------

st.markdown("""
            <style>
            .lang-card{
                    background:rgba(255,255,255,0.08);
                    padding:28px;
                    border-radius:22px;
                    margin-top:30px;
                    
                    display:flex;
                    flex-direction:column;
                    align-items:center;
                    justify-content:center;

                    text-align:center;
                    min-height:220px;
            }
            .lang-card h3{
                    opacity:0.75;
                    margin-bottom:12px;
            }
            .lang-card h1{
                    font-size:42px;
                    font-weight:800;
                    margin:0;
                    line-height:1.2;
            }
            .lang-card p{
                    font-size:16px;
                    opacity:0.85;
                    margin-top:12px;
                    min-height:100px;
            }
            </style>""",unsafe_allow_html=True)

st.markdown("<h2 style = 'margin-top:40px;'>Your Language Preference</h2>",unsafe_allow_html=True)

lang_placeholder = st.empty()
lang = wrapped['Top_lang']
coun = wrapped['Top_lang_count']

typed_lang = ""


for ch in lang:
    typed_lang += ch
    lang_placeholder.markdown(f"""
        <div class="lang-card">
            <h3>Most Watched Language</h3>
            <h1>{typed_lang}</h1>
        </div>""",unsafe_allow_html=True)
    time.sleep(0.12)
time.sleep(0.06)

for i in range(1,coun+1):
    lang_placeholder.markdown(f"""
        <div class="lang-card">
            <h3>Most Watched Language</h3>
            <h1>{lang}</h1>
            <p>Watched {i} times</p>
        </div>""",unsafe_allow_html=True)
    time.sleep(0.12)