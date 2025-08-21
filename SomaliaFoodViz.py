import pandas as pd
import plotly.express as px

# Load the cleaned data
df = pd.read_csv("cleaned_somalia_food_insecurity.csv")

# Inspect the data
print("Columns available:", df.columns)

# Convert projection_start to datetime if present
if 'projection_start' in df.columns:
    df['projection_start'] = pd.to_datetime(df['projection_start'], errors='coerce')

# 📊 1. Regional distribution of IPC Phase 3+
if 'geographic_unit_full_name' in df.columns and 'pct_phase3' in df.columns:
    fig1 = px.bar(
        df,
        x='geographic_unit_full_name',
        y='pct_phase3',
        color='geographic_unit_full_name',
        title='Phase 3+ Food Insecurity by Region',
        labels={'pct_phase3': 'Percent in Phase 3+'}
    )
    fig1.show()

# 📈 2. Trend over time (if time info exists)
if 'projection_start' in df.columns and 'pct_phase3' in df.columns:
    fig2 = px.line(
        df,
        x='projection_start',
        y='pct_phase3',
        color='geographic_unit_full_name',
        title='Trend of IPC Phase 3+ Over Time by Region',
        labels={'pct_phase3': 'Percent in Phase 3+'}
    )
    fig2.show()

# 🧱 3. Stacked bar chart for IPC Phases (3, 4, 5)
if all(col in df.columns for col in ['pct_phase3', 'pct_phase4', 'pct_phase5']):
    stacked_df = df[['geographic_unit_full_name', 'pct_phase3', 'pct_phase4', 'pct_phase5']].dropna()
    stacked_df = stacked_df.groupby('geographic_unit_full_name').mean().reset_index()

    fig3 = px.bar(
        stacked_df,
        x='geographic_unit_full_name',
        y=['pct_phase3', 'pct_phase4', 'pct_phase5'],
        title='Average Food Insecurity Levels by Region (IPC Phases 3–5)',
        labels={'value': 'Percent', 'geographic_unit_full_name': 'Region'},
        barmode='stack'
    )
    fig3.show()




import plotly.express as px

# Ensure projection_start is in datetime format
df['projection_start'] = pd.to_datetime(df['projection_start'])

# Filter the most recent projection
latest = df[df['projection_start'] == df['projection_start'].max()]

# Drop missing regions or values
latest = latest.dropna(subset=['geographic_unit_full_name', 'value'])

# Create bar chart of value per region
fig = px.bar(
    latest,
    x='geographic_unit_full_name',
    y='value',
    color='geographic_unit_full_name',
    title='Somalia: Food Insecurity by Region (Latest Projection)',
    labels={'value': 'IPC Phase Value', 'geographic_unit_full_name': 'Region'}
)

fig.update_layout(xaxis_tickangle=-45)
fig.show()


df = pd.read_csv('ipcphase.csv')  # or however you're loading it
# cleaning steps...
df = df.dropna()

# 👇 PASTE THIS BELOW everything
import plotly.express as px

df['projection_start'] = pd.to_datetime(df['projection_start'])
latest = df[df['projection_start'] == df['projection_start'].max()]
latest = latest.dropna(subset=['geographic_unit_full_name', 'value'])

fig = px.bar(
    latest,
    x='geographic_unit_full_name',
    y='value',
    color='geographic_unit_full_name',
    title='Somalia: Food Insecurity by Region (Latest Projection)',
    labels={'value': 'IPC Phase Value', 'geographic_unit_full_name': 'Region'}
)

fig.update_layout(xaxis_tickangle=-45)
fig.show()