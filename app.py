import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from preprocessing import load_and_clean, get_platform_stats

# ── Page Config ──────────────────────────────────────────────
st.set_page_config(
    page_title="Social Media Analytics",
    page_icon="📊",
    layout="wide"
)

# ── Load Data ─────────────────────────────────────────────────
DATA_PATH = "data/social_media_usage.csv"

@st.cache_data
def load_data():
    return load_and_clean(DATA_PATH)

df = load_data()
platform_stats = get_platform_stats(df)

# ── Sidebar ───────────────────────────────────────────────────
st.sidebar.title("🔍 Filters")
selected_apps = st.sidebar.multiselect(
    "Select Platform(s)",
    options=df['App'].unique().tolist(),
    default=df['App'].unique().tolist()
)
selected_types = st.sidebar.multiselect(
    "User Type",
    options=['Light', 'Moderate', 'Heavy', 'Addicted'],
    default=['Light', 'Moderate', 'Heavy', 'Addicted']
)

filtered_df = df[
    df['App'].isin(selected_apps) &
    df['User_Type'].isin(selected_types)
]

# ── Title ─────────────────────────────────────────────────────
st.title("📱 Social Media Analytics Dashboard")
st.markdown("Insights across platforms — usage, engagement & behaviour")
st.divider()

# ── KPI Cards ─────────────────────────────────────────────────
k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("👥 Total Users", len(filtered_df))
k2.metric("⏱ Avg Daily Minutes", round(filtered_df['Daily_Minutes'].mean(), 1))
k3.metric("📝 Avg Posts/Day", round(filtered_df['Posts_Per_Day'].mean(), 1))
k4.metric("❤️ Avg Likes/Day", round(filtered_df['Likes_Per_Day'].mean(), 1))
k5.metric("🔥 Avg Engagement", round(filtered_df['Engagement_Rate'].mean(), 2))
st.divider()

# ── Row 1: Platform Distribution + Time Spent ─────────────────
c1, c2 = st.columns(2)

with c1:
    st.subheader("📊 Users per Platform")
    fig1 = px.bar(
        platform_stats[platform_stats['App'].isin(selected_apps)],
        x='App', y='Users', color='App',
        text='Users', color_discrete_sequence=px.colors.qualitative.Bold
    )
    fig1.update_layout(showlegend=False, height=350)
    st.plotly_chart(fig1, use_container_width=True)

with c2:
    st.subheader("⏰ Avg Daily Time per Platform")
    fig2 = px.bar(
        platform_stats[platform_stats['App'].isin(selected_apps)],
        x='App', y='Avg_Daily_Minutes', color='App',
        text='Avg_Daily_Minutes', color_discrete_sequence=px.colors.qualitative.Pastel
    )
    fig2.update_layout(showlegend=False, height=350)
    st.plotly_chart(fig2, use_container_width=True)

# ── Row 2: Engagement Rate + User Type ────────────────────────
c3, c4 = st.columns(2)

with c3:
    st.subheader("🔥 Avg Engagement Rate by Platform")
    fig3 = px.bar(
        platform_stats[platform_stats['App'].isin(selected_apps)]
            .sort_values('Avg_Engagement', ascending=True),
        x='Avg_Engagement', y='App', orientation='h',
        color='Avg_Engagement', color_continuous_scale='OrRd'
    )
    fig3.update_layout(height=350)
    st.plotly_chart(fig3, use_container_width=True)

with c4:
    st.subheader("👤 User Type Distribution")
    user_type_counts = filtered_df['User_Type'].value_counts().reset_index()
    fig4 = px.pie(
        user_type_counts, names='User_Type', values='count',
        hole=0.4, color_discrete_sequence=px.colors.qualitative.Set2
    )
    fig4.update_layout(height=350)
    st.plotly_chart(fig4, use_container_width=True)

# ── Row 3: Scatter + Box Plot ──────────────────────────────────
c5, c6 = st.columns(2)

with c5:
    st.subheader("📈 Posts vs Likes (per user)")
    fig5 = px.scatter(
        filtered_df, x='Posts_Per_Day', y='Likes_Per_Day',
        color='App', hover_data=['User_ID', 'Daily_Minutes'],
        size='Follows_Per_Day', size_max=20
    )
    fig5.update_layout(height=350)
    st.plotly_chart(fig5, use_container_width=True)

with c6:
    st.subheader("📦 Daily Minutes Distribution by Platform")
    fig6 = px.box(
        filtered_df, x='App', y='Daily_Minutes',
        color='App', points='all'
    )
    fig6.update_layout(showlegend=False, height=350)
    st.plotly_chart(fig6, use_container_width=True)

# ── Row 4: Heatmap ────────────────────────────────────────────
# ── Row 4: Heatmap ────────────────────────────────────────────
st.subheader("🌡️ Metric Heatmap by Platform")

heatmap_data = platform_stats[platform_stats['App'].isin(selected_apps)].copy()
metrics = ['Avg_Daily_Minutes', 'Avg_Posts', 'Avg_Likes', 'Avg_Follows', 'Avg_Engagement']
labels  = ['Avg Minutes', 'Avg Posts', 'Avg Likes', 'Avg Follows', 'Avg Engagement']

z_vals = heatmap_data[metrics].values.tolist()
y_vals = heatmap_data['App'].tolist()

fig7 = go.Figure(data=go.Heatmap(
    z=z_vals,
    x=labels,
    y=y_vals,
    colorscale='Blues'
))
fig7.update_layout(height=350)
st.plotly_chart(fig7, use_container_width=True)

# ── Raw Data Table ─────────────────────────────────────────────
with st.expander("📋 View Raw Data"):
    st.dataframe(filtered_df, use_container_width=True)
