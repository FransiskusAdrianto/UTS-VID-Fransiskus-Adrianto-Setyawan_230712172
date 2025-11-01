import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec

# Load data
df = pd.read_excel('Copy of finalProj_df.xlsx')
df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
df = df.dropna(subset=['order_date'])

# ========================
#  Monthly Sales Trend
# ========================
monthly_sales = df.groupby(df['order_date'].dt.to_period('M'))['before_discount'].sum().to_timestamp()

# ========================
#  Top 5 Product Categories
# ========================
category_sales = df.groupby('category')['before_discount'].sum().sort_values(ascending=False).head(5)

# ========================
# Visualization Dashboard Layout
# ========================
plt.figure(figsize=(13,6))
gs = GridSpec(1, 2, width_ratios=[2, 1], wspace=0.35)

# --- Left: Monthly Sales Trend ---
ax1 = plt.subplot(gs[0])
ax1.plot(monthly_sales.index, monthly_sales.values, marker='o', linewidth=2, color='#1f77b4')
ax1.set_title('Monthly Sales Trend', fontsize=15, fontweight='bold')
ax1.set_xlabel('Month', fontsize=12)
ax1.set_ylabel('Sales (before_discount)', fontsize=12)
ax1.grid(axis='y', linestyle='--', linewidth=0.5, alpha=0.6)

# Annotate each point with short labels
for x, y in zip(monthly_sales.index, monthly_sales.values):
    ax1.text(x, y * 1.02, f"{y/1000:.0f}K", ha='center', va='bottom', fontsize=9, color='gray')

# Highlight the peak
max_idx = monthly_sales.idxmax()
max_val = monthly_sales.max()
ax1.annotate(f'Peak: {max_val:,.0f}', xy=(max_idx, max_val),
             xytext=(max_idx, max_val*1.1),
             arrowprops=dict(arrowstyle='->', linewidth=1.2, color='gray'),
             fontsize=10, color='black')

ax1.spines['top'].set_visible(False)
ax1.spines['right'].set_visible(False)
ax1.set_ylim(0, max_val * 1.2)

# --- Right: Top 5 Product Categories ---
ax2 = plt.subplot(gs[1])
bars = ax2.barh(category_sales.index[::-1], category_sales.values[::-1], color='#ff7f0e')
ax2.set_title('Top 5 Product Categories', fontsize=15, fontweight='bold')
ax2.set_xlabel('Total Sales (before_discount)', fontsize=12)
ax2.set_ylabel('Category', fontsize=12)
ax2.grid(axis='x', linestyle='--', linewidth=0.5, alpha=0.6)

# Label values at end of each bar
for bar in bars:
    width = bar.get_width()
    ax2.text(width + (width * 0.01), bar.get_y() + bar.get_height()/2, f'{width:,.0f}', va='center', fontsize=9)

ax2.spines['top'].set_visible(False)
ax2.spines['right'].set_visible(False)

# --- Dashboard Title ---
plt.suptitle('Sales Performance Overview', fontsize=17, fontweight='bold')
plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig('sales_performance_overview.png', dpi=150, bbox_inches='tight')
plt.show()