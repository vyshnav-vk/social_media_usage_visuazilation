# 📱 Social Media Analytics Dashboard

A data visualization project built with **Python** and **Streamlit** that analyzes social media usage patterns across multiple platforms. This dashboard provides meaningful, interactive insights into user behavior, engagement metrics, and platform comparisons — making it a great portfolio project for data science and analytics.

---

## 🗂️ Project Structure

```
social_media_dashboard/
├── app.py                  # Main Streamlit dashboard application
├── preprocessing.py        # Data cleaning and feature engineering
├── requirements.txt        # Python dependencies
└── data/
    └── social_media.csv    # Input dataset
```

---

## 📊 Dataset

The dataset contains social media usage records across multiple platforms with the following columns:

| Column | Description |
|---|---|
| `User_ID` | Unique identifier for each user |
| `App` | Social media platform (Instagram, TikTok, Twitter, etc.) |
| `Daily_Minutes` | Time spent on the platform per day (in minutes) |
| `Posts_Per_Day` | Number of posts made per day |
| `Likes_Per_Day` | Number of likes given per day |
| `Follows_Per_Day` | Number of accounts followed per day |

---

## ⚙️ Data Preprocessing

Handled in `preprocessing.py`:

- Removed duplicates and null values
- Enforced correct data types for all numeric columns
- **Derived Features:**
  - `Daily_Hours` — converts minutes to hours for readability
  - `Engagement_Rate` — computed as `(Likes + Follows) / Posts` per user
  - `User_Type` — categorizes users into **Light**, **Moderate**, **Heavy**, or **Addicted** based on daily usage time

---

## 📈 Dashboard Features

### 🔢 KPI Cards
At-a-glance metrics for the filtered dataset:
- Total Users
- Average Daily Minutes
- Average Posts per Day
- Average Likes per Day
- Average Engagement Rate

### 📊 Visualizations

| Chart | Insight |
|---|---|
| **Users per Platform** | Which platforms have the most users |
| **Avg Daily Time per Platform** | Which app is most time-consuming |
| **Engagement Rate by Platform** | Which platform drives the most interaction |
| **User Type Distribution** | Donut chart of Light / Moderate / Heavy / Addicted users |
| **Posts vs Likes Scatter** | Relationship between posting frequency and likes received |
| **Daily Minutes Box Plot** | Spread and outliers of usage time per platform |
| **Metric Heatmap** | Side-by-side comparison of all metrics across platforms |
| **Raw Data Table** | Filterable and sortable view of the full dataset |

### 🔍 Sidebar Filters
- Filter by **Platform** (multi-select)
- Filter by **User Type** (Light, Moderate, Heavy, Addicted)

All charts update dynamically based on the selected filters.

---

## 🚀 Getting Started

### 1. Clone or download the project
```bash
git clone https://github.com/your-username/social-media-dashboard.git
cd social-media-dashboard
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Add your dataset
Place your CSV file at:
```
data/social_media.csv
```
Make sure columns are named exactly: `User_ID`, `App`, `Daily_Minutes`, `Posts_Per_Day`, `Likes_Per_Day`, `Follows_Per_Day`

### 4. Run the dashboard
```bash
streamlit run app.py
```

The app will open automatically at `http://localhost:8501`

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| **Python 3.x** | Core language |
| **Streamlit** | Dashboard framework |
| **Pandas** | Data manipulation & preprocessing |
| **Plotly** | Interactive charts and visualizations |

---

## ☁️ Deployment (Optional)

You can deploy this for free on **Streamlit Cloud**:

1. Push the project to a GitHub repository
2. Go to [streamlit.io/cloud](https://streamlit.io/cloud)
3. Connect your GitHub repo
4. Set `app.py` as the entry point
5. Click **Deploy** — your dashboard will be live with a public URL!

---

## 💡 Key Insights You Can Discover

- Which social media platform keeps users engaged the longest
- Whether posting more content leads to more likes
- The distribution of casual vs. heavy users across platforms
- Which platforms have the highest engagement rates
- Outliers — users with unusually high or low activity

---

## 🙋 Author

Built as a learning and portfolio project to demonstrate data preprocessing, exploratory data analysis (EDA), and interactive dashboard development using Python.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
