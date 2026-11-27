# Instragram-analytics-dashboard
# Instagram Analytics Dashboard

An analysis of 6 months of Instagram account data (Jan - Jun 2025) to understand follower growth, reach, and which content performs best. Built with Python for the analysis and an interactive HTML dashboard for the results.

**Live dashboard:** https://swatikhairnar70-art.github.io/Instragram-analytics-dashboard/

## Dataset

180 days of daily account data (`instagram_analytics.csv`) with these columns:
`date`, `day_of_week`, `posts_count`, `post_type`, `likes`, `comments`, `shares`, `saves`, `reach`, `impressions`, `profile_visits`, `total_followers`

Note: 87 rows have an empty `post_type`. These are days with no post, not missing data.

## Tools Used

- **Python** (Pandas, Matplotlib) for cleaning, analysis and charts
- **HTML, JavaScript, Chart.js** for the interactive dashboard

## What I Did

1. Loaded and cleaned the data with Pandas (date conversion, handling days with no posts)
2. Visualized follower growth over time with Matplotlib
3. Compared impressions across Video, Photo and Reel posts
4. Calculated engagement rate = (likes + comments + shares + saves) / reach
5. Built a dashboard with KPI cards and month and post-type filters

## Key Insights

- Followers grew from 5,035 to 8,530 (+3,495, about 69%) in six months, roughly 19 new followers per day.
- Days with a post averaged about 2,160 reach versus about 520 on days without a post (around 4x higher).
- Carousels had the highest engagement rate (28.9%). Photos had the most likes and impressions per post.
- Tuesday and Saturday posts had the best engagement rate. Thursday and Friday posts had the highest impressions.
- Follower growth stayed steady even on non-posting days, so growth is not driven by single posts alone.

## Charts

![Followers over time](time_vs_followers_line.png)

![Impressions comparison](impression_comparision.png)

## Project Structure

- `index.html`: interactive dashboard
- `visualizing_instagram.py`: Python analysis and Matplotlib charts
- `instagram_analytics.csv` / `instagram_analytics.xlsx`: dataset
- `time_vs_followers_line.png`, `impression_comparision.png`: charts
- `README.md`

## How to Run

1. Install the libraries: `pip install pandas matplotlib openpyxl`
2. Run the analysis: `python visualizing_instagram.py`
3. Open `index.html` in a browser to see the dashboard (needs an internet connection for the charts library)


