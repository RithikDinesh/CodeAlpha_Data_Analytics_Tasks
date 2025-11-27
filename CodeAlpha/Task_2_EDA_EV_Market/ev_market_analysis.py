import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.ticker as ticker
import warnings

warnings.filterwarnings('ignore')
sns.set_style("whitegrid")

try:
    df = pd.read_csv("Task_2_EDA_EV_Market\EV_Dataset.csv")
except:
    print("Error: File not found.")
    exit()

cols = df.columns.tolist()

year_col = next((c for c in cols if 'year' in c.lower()), None)
state_col = next((c for c in cols if 'state' in c.lower()), None)
sales_col = next((c for c in cols if 'quantity' in c.lower() or 'sales' in c.lower() or 'ev' in c.lower()), None)

if not year_col: year_col = cols[1]
if not state_col: state_col = cols[0]
if not sales_col: sales_col = cols[-1]

print(f"Mapping: State='{state_col}', Year='{year_col}', Sales='{sales_col}'")

df[sales_col] = pd.to_numeric(df[sales_col].astype(str).str.replace(',', ''), errors='coerce').fillna(0)
df[year_col] = pd.to_numeric(df[year_col], errors='coerce').fillna(0).astype(int)
df = df[df[year_col] > 2000] 

df_state_total = df.groupby(state_col)[sales_col].sum().reset_index()
top_states = df_state_total.sort_values(sales_col, ascending=False).head(10)

df_year_total = df.groupby(year_col)[sales_col].sum().reset_index()

fig, axes = plt.subplots(2, 2, figsize=(16, 10))
fig.suptitle('EV Adoption Report: Trends & Leaders', fontsize=22, weight='bold')

sns.barplot(data=top_states, x=sales_col, y=state_col, palette='viridis', ax=axes[0, 0])
axes[0, 0].set_title('Top 10 States by Total Volume', fontsize=14)
axes[0, 0].set_xlabel('')
axes[0, 0].xaxis.set_major_formatter(ticker.EngFormatter())

sns.lineplot(data=df_year_total, x=year_col, y=sales_col, marker='o', linewidth=3, color='#007acc', ax=axes[0, 1])
axes[0, 1].set_title('National EV Sales Growth (Year-on-Year)', fontsize=14)
axes[0, 1].set_ylabel('Total Vehicles Sold')
axes[0, 1].yaxis.set_major_formatter(ticker.EngFormatter())
axes[0, 1].grid(True, linestyle='--', alpha=0.7)

top_5_names = top_states[state_col].tolist()[:5]
df_top_5_trend = df[df[state_col].isin(top_5_names)]

sns.lineplot(data=df_top_5_trend, x=year_col, y=sales_col, hue=state_col, ax=axes[1, 0], palette='tab10')
axes[1, 0].set_title('Performance of Top 5 States Over Time', fontsize=14)
axes[1, 0].legend(title='State')
axes[1, 0].yaxis.set_major_formatter(ticker.EngFormatter())

sns.boxplot(x=df[sales_col], ax=axes[1, 1], color='#ff9999')
axes[1, 1].set_title('Distribution of Sales Data (Anomaly Detection)', fontsize=14)
axes[1, 1].set_xlabel('Sales Quantity (Log Scale for visibility)')
axes[1, 1].set_xscale('log')

plt.subplots_adjust(hspace=0.4, wspace=0.3)
plt.show()
print(f"Leading State: {top_states.iloc[0][state_col]}")