import pandas as pd
import matplotlib.pyplot as plt

#load data
df = pd.read_csv('Instragram visualizaation/instagram_analytics.csv')
df.to_excel('Instragram visualizaation/instagram_analytics.xlsx', index=False)

#clean data
df.dropna(subset=['date','day_of_week','posts_count','post_type','likes','comments','shares','saves','reach','impressions','profile_visits','total_followers'])


#line chart
df['date'] = pd.to_datetime(df['date'])
df = df.sort_values('date')

plt.figure(figsize=(8,5))
plt.plot(df['date'], df['total_followers'], color='teal')
plt.xlabel('Dates')
plt.ylabel('Follower over Time')
plt.grid()
plt.tight_layout()
plt.savefig('Instragram visualizaation/time_vs_followers_line.png')
plt.show()

#line chart
engangement_by_type = df.pivot_table(index='date', columns='post_type',values='impressions',aggfunc='sum').fillna(0)


fig, ax = plt.subplots(1,3, figsize=(16,6))

#first subplot:video
ax[0].plot(engangement_by_type.index, engangement_by_type['Video'], color='teal')
ax[0].set_title('Impressions of Vedios')
ax[0].set_xlabel('Months')
ax[0].set_ylabel('Number of Impressions')

#second subplot:photo
ax[1].plot(engangement_by_type.index, engangement_by_type['Photo'], color='blue')
ax[1].set_title('Impressions of photo')
ax[1].set_xlabel('Months')
ax[1].set_ylabel('Number of Impressions')

#third subplot:Reel
ax[2].plot(engangement_by_type.index, engangement_by_type['Reel'], color='orange')
ax[2].set_title('Impressions of Reel')
ax[2].set_xlabel('Months')
ax[2].set_ylabel('Number of Impressions')

plt.suptitle('Comparision of Vedio, Photo and Reels Impressions over a time')
plt.savefig('Instragram visualizaation/impression_comparision.png')
plt.tight_layout()
plt.show()