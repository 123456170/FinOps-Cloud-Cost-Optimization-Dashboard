import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="FinOps Cloud Cost Optimizer", layout="wide")
st.title("🚀 FinOps Cloud Cost Optimization Dashboard")
st.markdown("### Simple Demo • No API Keys Required • Mock Data Included")

# Sample Billing Data
data = {
    'Service': ['EC2', 'S3', 'RDS', 'Lambda', 'EBS', 'CloudFront'],
    'Monthly Spend': [4500, 1200, 800, 300, 1500, 450],
    'Utilization %': [25, 85, 40, 95, 10, 60],
    'Resource Count': [45, 120, 8, 150, 60, 12]
}
df = pd.DataFrame(data)

total_spend = df['Monthly Spend'].sum()

st.metric("Current Monthly Spend", f"${total_spend:,}")

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("🔍 Waste Identification (Util < 30%)")
    waste = df[df['Utilization %'] < 30].copy()
    waste['Potential Savings $'] = (waste['Monthly Spend'] * 0.6).astype(int)
    st.dataframe(waste, use_container_width=True)

with col2:
    fig = px.bar(df, x='Service', y='Monthly Spend', color='Utilization %',
                 title="Monthly Spend by Service", color_continuous_scale='RdYlGn_r')
    st.plotly_chart(fig, use_container_width=True)

st.subheader("💡 Right-Sizing Recommendations")
for _, row in df.iterrows():
    if row['Utilization %'] < 50:
        st.warning(f"**{row['Service']}** → Low utilization ({row['Utilization %']}%). Consider right-sizing or stopping idle resources. Est. savings: **${int(row['Monthly Spend']*0.4)}**/month")

st.subheader("📊 Savings Estimator")
commit = st.slider("Commitment Coverage (RI / Savings Plans) %", 0, 100, 45)
rate = st.slider("Average Savings Rate %", 0, 70, 38)
est_savings = total_spend * (commit/100) * (rate/100)
st.metric("Estimated Monthly Savings", f"${est_savings:,.0f}", f"{(est_savings/total_spend*100):.1f}%")

st.markdown("### Quick Wins (Week 1)")
st.info("""
• Identify & delete unattached EBS volumes  
• Stop idle EC2 instances (util < 10%)  
• Clean unused Elastic IPs & snapshots  
• Implement proper tagging strategy
""")

if st.button("Export Cost Report"):
    csv = df.to_csv(index=False)
    st.download_button("📥 Download CSV Report", csv, "finops_cost_report.csv", "text/csv")