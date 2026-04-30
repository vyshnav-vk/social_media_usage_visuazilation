import pandas as pd

def load_and_clean(filepath):
    # Load dataset
    df = pd.read_csv(filepath)

    # Rename columns for clarity
    df.columns = ['User_ID', 'App', 'Daily_Minutes',
                  'Posts_Per_Day', 'Likes_Per_Day', 'Follows_Per_Day']

    # Drop duplicates and nulls
    df = df.drop_duplicates()
    df = df.dropna()

    # Ensure correct data types
    df['Daily_Minutes'] = pd.to_numeric(df['Daily_Minutes'], errors='coerce')
    df['Posts_Per_Day'] = pd.to_numeric(df['Posts_Per_Day'], errors='coerce')
    df['Likes_Per_Day'] = pd.to_numeric(df['Likes_Per_Day'], errors='coerce')
    df['Follows_Per_Day'] = pd.to_numeric(df['Follows_Per_Day'], errors='coerce')

    # Drop rows where conversion failed
    df = df.dropna()

    # Derived columns
    df['Daily_Hours'] = (df['Daily_Minutes'] / 60).round(2)

    df['Engagement_Rate'] = (
        (df['Likes_Per_Day'] + df['Follows_Per_Day']) /
        (df['Posts_Per_Day'].replace(0, 1))
    ).round(2)

    df['User_Type'] = pd.cut(
        df['Daily_Minutes'],
        bins=[0, 60, 180, 360, 9999],
        labels=['Light', 'Moderate', 'Heavy', 'Addicted']
    )

    return df


def get_platform_stats(df):
    return df.groupby('App').agg(
        Users=('User_ID', 'count'),
        Avg_Daily_Minutes=('Daily_Minutes', 'mean'),
        Avg_Posts=('Posts_Per_Day', 'mean'),
        Avg_Likes=('Likes_Per_Day', 'mean'),
        Avg_Follows=('Follows_Per_Day', 'mean'),
        Avg_Engagement=('Engagement_Rate', 'mean')
    ).round(2).reset_index()
