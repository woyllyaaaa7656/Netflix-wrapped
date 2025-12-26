import pandas as pd
dat = pd.read_csv("C:/Users/mohit/OneDrive/Desktop/Netflix/Netdata.csv")

dat['watch_date'] = pd.to_datetime(dat['watch_date'],dayfirst = True,errors = 'coerce')
dat['subscription_start_date'] = pd.to_datetime(dat['subscription_start_date'],dayfirst = True,errors='coerce')
dat['created_at'] = pd.to_datetime(dat['created_at'],errors = 'coerce') #we use errors = coerce so as to handle the invalid or uninterpretable datetime data

dat25 = dat[dat['watch_date'].dt.year == 2025].copy()
dat25user = dat25[dat25['user_id'] == 'user_04863'].copy()
dat25user = dat25user.drop_duplicates(subset = 'session_id')

#Cross checking whether all dats we took are of 2025's year

#making sep columns for months,day,hour
dat25user['month'] = dat25user['watch_date'].dt.month
dat25user['month_name'] = dat25user['watch_date'].dt.month_name()
dat25user['day'] = dat25user['watch_date'].dt.day_name()
dat25user['hours'] = dat25user['created_at'].dt.hour

dat25user['completed'] = dat25user['progress_percentage'] >= 90

#print(dat25[['day','hours','month_name','month','completed']].head())

def gen_wrapp(dat25user):
    ##total time watched in yr '25
    totmins = dat25user['watch_duration_minutes'].sum()
    tothrs  = round(totmins/60,1)

    ##Most watched content
    maxxc = dat25user['content_type'].value_counts().idxmax()
    movies = dat25user[dat25user['content_type'] == 'Movie']
    series = dat25user[dat25user['content_type'] == 'TV Series']
    doc = dat25user[dat25user['content_type'] == 'Documentary']
    Stdup = dat25user[dat25user['content_type'] == 'Stand-up Comedy']
    mostm = movies.groupby('title')['watch_duration_minutes'].sum().sort_values(ascending = False).head(5)
    mosts = series.groupby('title')['watch_duration_minutes'].sum().sort_values(ascending = False).head(5)
    mostd = doc.groupby('title')['watch_duration_minutes'].sum().sort_values(ascending = False).head(5)
    moststd = Stdup.groupby('title')['watch_duration_minutes'].sum().sort_values(ascending = False).head(5)


    ##most watched language

    mostl = dat25user['language'].value_counts()
    topl = mostl.idxmax()
    topc = mostl.max()

    ##netflix og or not,mins watched

    og = dat25user['is_netflix_original'].value_counts()    
    orig = og.get(True, 0)
    nonorig = og.get(False, 0)
    netog = dat25user[dat25user['is_netflix_original'] == True]['watch_duration_minutes'].sum()
    netnog = dat25user[dat25user['is_netflix_original'] == False]['watch_duration_minutes'].sum()
    netog = round((netog/60),1)
    netnog = round((netnog/60),1)

    if netog > netnog:
        ogt = dat25user['is_netflix_original'].value_counts(normalize = True) * 100


    ##Genre

    gen = dat25user['genre_primary'].value_counts()

    ##completed and leftout titles

    comp = dat25user[dat25user['progress_percentage'] >= 70]
    incomp = dat25user[dat25user['progress_percentage']<70]
    compt = comp['title'].nunique()
    incompt = incomp['title'].nunique()

    ##which month most watched

    monthh = dat25user.groupby('month_name')['watch_duration_minutes'].sum().sort_values(ascending = False)
    tmonthh = monthh.idxmax()
    minmonthh = (monthh.max())/60


    ##weekend or weekday watcher

    dat25user['watch_date'] = pd.to_datetime(dat25user['watch_date'])
    dat25user['day_name'] = dat25user['watch_date'].dt.day_name()
    daywise = dat25user.groupby('day_name')['watch_duration_minutes'].sum().sort_values(ascending = False)
    weekend = ['Saturday','Sunday']
    avail = [day for day in weekend if day in daywise.index] #how to handle when no sat value is there but still i gotta put in condition
    weekends = daywise.loc[avail].sum()
    weekday = daywise.drop(avail).sum() if not daywise.drop(avail).empty else 0


    if(weekends>weekday):
        y = weekends
    else:
        y = weekday

    #titles watched era

    yrr = dat25user['release_year'].median()
    if yrr < 1980:
        x = "📼 The Retro Classics Era"
    elif 1980<=yrr<1990:
        x = "🎞️ The Vintage 80s Era"
    elif 1990<=yrr<2000:
        x = "📺 The Iconic 90s Era"
    elif 2000<=yrr<2010:
        x = "🎬 The Noughties Era"
    elif 2010<=yrr<2020:
        x = "📽️ The Modern 2010s Era"
    else:
        x = "🎥 The New-Age Streaming Era"

    #Netflix Persona card

    #style:netflix trailer like

    name = dat25user['first_name'].iloc[0]

    return{
        "name":name,
        'Total_mins':totmins,
        "Total_hours":tothrs,
        "Top_content_type":maxxc,
        "Top_movies": list(mostm.index),
        "Top_Series":list(mosts.index),
        "Top_Documentary":list(mostd.index),
        "Top_Standup":list(moststd.index),
        "Netflix OG hours" : netog,
        "Netflix non-OG hours":netnog,
        "genre_counts":gen.to_dict(),
        "Completed_titles":compt,
        "Incomplete_titles":incompt,
        "Week or Weekend":y,
        "Era":x
    }


