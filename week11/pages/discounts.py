# pages/discounts.py — Diagnose: "How do discounts affect profit?"
# Squiggle level 3: one level further DOWN — from sub-categories to order lines,
# split by whether the line was sold at a discount
import streamlit as st
from utils import load_data, kpis

df = load_data()
period = f"{df['order_year'].min()}–{df['order_year'].max()}"
discounted = df[df['discount'] > 0]
full_price = df[df['discount'] == 0]
disc, full = kpis(discounted), kpis(full_price)      # margin defined once, in utils.py

share = disc['sales'] / df['sales'].sum()
gap = (disc['margin'] - full['margin']) * 100        # percentage points
loss_lines = df['profit'].lt(0).sum()

st.title('How do discounts affect profit?')
st.caption(f'All Superstore order lines, {period}: discounted lines (discount > 0) '
           f'compared with full-price lines.')

# KPI band — the page's question in three numbers
c1, c2, c3 = st.columns(3)
c1.metric('Share of sales at a discount', f'{share:.0%}',
          border=True, height='stretch')
# delta starts with '-' when negative, so Streamlit draws the arrow the right way
c2.metric('Margin on discounted lines', f"{disc['margin']:.1%}",
          f'{gap:+.1f} pts vs full price ({full["margin"]:.1%})',
          delta_color='blue' if gap >= 0 else 'orange',
          border=True, height='stretch')
c3.metric('Loss-making order lines', f'{loss_lines:,} of {len(df):,}',
          border=True, height='stretch')
