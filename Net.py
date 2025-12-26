import pandas as pd
dat = pd.read_csv("C:/Users/mohit/OneDrive/Desktop/Netflix/Netdata.csv")

#print(dat.head())
#print(dat.columns)

#print('*'*100)
#print(dat.dtypes)
#print('*'*100)


dat['watch_date'] = pd.to_datetime(dat['watch_date'],dayfirst = True,errors = 'coerce')
dat['subscription_start_date'] = pd.to_datetime(dat['subscription_start_date'],dayfirst = True,errors='coerce')
dat['created_at'] = pd.to_datetime(dat['created_at'],errors = 'coerce') #we use errors = coerce so as to handle the invalid or uninterpretable datetime data

#print(dat['user_id'].value_counts().sort_values(ascending = False))

#print(dat['watch_date'].head())
#We will try to make a wrapped with the data of 2025
dat25 = dat[dat['watch_date'].dt.year == 2025].copy()
dat25user = dat25[dat25['user_id'] == 'user_04863'].copy()
#print(dat25user)

dat25user = dat25user.drop_duplicates(subset = 'session_id')
#print(dat25user)

#pd.to_csv('C:/Users/mohit/OneDrive/Desktop/Netflix/user_04863.csv')

#Cross checking whether all dats we took are of 2025's year
#print(dat25['watch_date'].dt.year.unique())

#making sep columns for months,day,hour
dat25user['month'] = dat25user['watch_date'].dt.month
dat25user['month_name'] = dat25user['watch_date'].dt.month_name()
dat25user['day'] = dat25user['watch_date'].dt.day_name()
dat25user['hours'] = dat25user['created_at'].dt.hour

dat25user['completed'] = dat25user['progress_percentage'] >= 90

#print(dat25[['day','hours','month_name','month','completed']].head())

##total time watched in yr '25

totmins = dat25user['watch_duration_minutes'].sum()
tothrs  = round(totmins/60,1)
print('*'*100)
print("You have watched",totmins,"mins in the year 2025.Thats",tothrs,"hours !")
print('*'*100)

##Most watched content

dat25user['content_type'].value_counts()
maxxc = dat25user['content_type'].value_counts().idxmax()
movies = dat25user[dat25user['content_type'] == 'Movie']
series = dat25user[dat25user['content_type'] == 'TV Series']
doc = dat25user[dat25user['content_type'] == 'Documentary']
Stdup = dat25user[dat25user['content_type'] == 'Stand-up Comedy']
mostm = movies.groupby('title')['watch_duration_minutes'].sum().sort_values(ascending = False).head(5)
mosts = series.groupby('title')['watch_duration_minutes'].sum().sort_values(ascending = False).head(5)
mostd = doc.groupby('title')['watch_duration_minutes'].sum().sort_values(ascending = False).head(5)
moststd = Stdup.groupby('title')['watch_duration_minutes'].sum().sort_values(ascending = False).head(5)

print("Your Most Watched Movies")
print(mostm)
print('*'*100)
print("Your Most Watched Series")
print(mosts)
print('*'*100)
print("Your Most Watched Documentary")
print(mostd)
print('*'*100)
print("Your Most Watched Standup Comedy Show")
print(moststd)
print('*'*100)

##most watched language

mostl = dat25user['language'].value_counts()
topl = mostl.idxmax()
topc = mostl.max()
print("your most watched Language is ",topl)
print("you have watched",topc,"titles in this language")
print('*'*100)

##netflix og or not,mins watched

og = dat25user['is_netflix_original'].value_counts()    

orig = og.get(True, 0)
nonorig = og.get(False, 0)
print(f"🎬 Netflix Originals watched:",orig)
print(f"🍿 Non-Originals watched: ",nonorig)
print('*'*100)

netog = dat25user[dat25user['is_netflix_original'] == True]['watch_duration_minutes'].sum()
netnog = dat25user[dat25user['is_netflix_original'] == False]['watch_duration_minutes'].sum()
print("Netflix Originals watched(Time in mins) : ",round((netog/60),1))
print('*'*100)
print("Netflix Non-originals watched(Time in mins) : ",round((netnog/60),1))
print('*'*100)

if netog > netnog:
    print("🔥 Originals were your comfort zone — Netflix understood the assignment.")
    ogt = dat25user['is_netflix_original'].value_counts(normalize = True) * 100
    print("Netflix Originals made up",round(ogt.get(True,0),1),"%of your watchlist")
else:
    print("🌎 You said ‘surprise me’ and Netflix delivered — variety was your thing.")
print('*'*100)

##Genre

gen = dat25user['genre_primary'].value_counts()
print("Your most watched Genre of this year(Drumrolls pleasee!!!)")
for genre,count in gen.items():
    print(genre,"=",count)
print('*'*100)
print("Looks like",gen.idxmax(),"has dominated the list with a count of",gen.max())
print('*'*100)

##completed and leftout titles

comp = dat25user[dat25user['progress_percentage'] >= 70]
incomp = dat25user[dat25user['progress_percentage']<70]

compt = comp['title'].nunique()
incompt = incomp['title'].nunique()

print("2025's Completion story")

print("Titles Completed",compt)
print("Titles Incompleted ",incompt)

if(compt>incompt):
    print("Y🔥 You usually finish what you start!")
else:
    print("👀 Lots of interesting starts — maybe time to lock in ?" )


##which month most watched

print('*'*100)
monthh = dat25user.groupby('month_name')['watch_duration_minutes'].sum().sort_values(ascending = False)
tmonthh = monthh.idxmax()
minmonthh = (monthh.max())/60
print("📆🍿Your binge-heavy month is : ",tmonthh,"with a watch time of ",minmonthh,"hours!!")
print('*'*100)

##weekend or weekday watcher

dat25user['watch_date'] = pd.to_datetime(dat25user['watch_date'])
dat25user['day_name'] = dat25user['watch_date'].dt.day_name()
daywise = dat25user.groupby('day_name')['watch_duration_minutes'].sum().sort_values(ascending = False)

weekend = ['Saturday','Sunday']
avail = [day for day in weekend if day in daywise.index] #how to handle when no sat value is there but still i gotta put in condition

weekends = daywise.loc[avail].sum()
weekday = daywise.drop(avail).sum()

if(weekends>weekday):
    print("You have watched more in weekends with a watch time of : ",round((weekend/60),1))
    y = weekends
else:
    print("You have watched more in weekdays with a watch time of : ",round((weekday/60),1))
    y = weekday

print('*'*100)


#titles watched era

yrr = dat25user['release_year'].median()

print("This year you loved to watch titles from the (Drumrolls!!)")

if yrr < 1980:
    x = "📼 The Retro Classics Era"
    print("📼 The Retro Classics Era")
elif 1980<=yrr<1990:
    print("🎞️ The Vintage 80s Era")
    x = "🎞️ The Vintage 80s Era"
elif 1990<=yrr<2000:
    print("📺 The Iconic 90s Era")
    x = "📺 The Iconic 90s Era"
elif 2000<=yrr<2010:
    print("🎬 The Noughties Era")
    x = "🎬 The Noughties Era"
elif 2010<=yrr<2020:
    print("📽️ The Modern 2010s Era")
    x = "📽️ The Modern 2010s Era"
else:
    print("🎥 The New-Age Streaming Era")
    x = "🎥 The New-Age Streaming Era"

#Netflix Persona card

#style:netflix trailer like

name = dat25user['first_name']

print("In a world where time is limited,",name,"binge-watched",tothrs,"of stories.")
print("They preferred",maxxc)
print("Spoke the language",topl)
print("And lived inside the ",gen.max(),"Universe")
print("They preferred",maxxc)
print("They lived in the",x)
print("They rose high in ",tmonthh,"and founght their biggest battles on",y)
print("Completed : ",compt)
print("Abandoned : ",incompt)
if netog>netnog :
    print("Featuring",netog,"mins of Netflix Originals")
print("Coming Soon : A Binge Watching Masterpiece of 2025")


