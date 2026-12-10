import pandas as pd
import streamlit as st
from io import StringIO

st.set_page_config(
    page_title="Poros Boutique Tester",
    page_icon="◌",
    layout="wide",
)

st.markdown(
    """
<style>
:root {
    --background: #FAFAF8;
    --sidebar: #F3F2EE;
    --surface: #FFFFFF;
    --text: #242421;
    --muted: #77746E;
    --border: #E5E2DC;
    --accent: #B85D43;
}

.stApp {
    background: var(--background);
    color: var(--text);
}

.block-container {
    max-width: 1080px;
    padding-top: 2.8rem;
    padding-bottom: 5rem;
    padding-left: 3rem;
    padding-right: 3rem;
}

[data-testid="stSidebar"] {
    background: var(--sidebar);
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] * {
    color: var(--text) !important;
}

[data-testid="stSidebar"] p {
    color: var(--muted) !important;
}

h1, h2, h3 {
    color: var(--text) !important;
    letter-spacing: -0.025em;
}

p {
    color: #5E5B55;
    line-height: 1.65;
}

.poros-header {
    padding: 1rem 0 2.6rem 0;
    border-bottom: 1px solid var(--border);
    margin-bottom: 2.4rem;
}

.poros-brand {
    color: var(--accent);
    font-size: 0.78rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.11em;
    margin-bottom: 1.2rem;
}

.poros-headline {
    color: var(--text);
    font-size: 3rem;
    max-width: 760px;
    line-height: 1.06;
    letter-spacing: -0.045em;
    font-weight: 560;
    margin-bottom: 1.15rem;
}

.poros-description {
    color: #66635D;
    max-width: 680px;
    font-size: 1.03rem;
    line-height: 1.7;
}

.section-label {
    color: var(--muted);
    text-transform: uppercase;
    letter-spacing: 0.10em;
    font-size: 0.72rem;
    font-weight: 650;
    margin-bottom: 0.8rem;
}

.network-summary {
    display: flex;
    flex-wrap: wrap;
    gap: 2.2rem;
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 1.4rem 1.5rem;
    margin-bottom: 2.2rem;
}

.summary-item {
    min-width: 130px;
}

.summary-value {
    color: var(--text);
    font-size: 1.7rem;
    font-weight: 600;
    letter-spacing: -0.03em;
}

.summary-label {
    color: var(--muted);
    font-size: 0.78rem;
    margin-top: 0.18rem;
}

div[data-baseweb="tab-list"] {
    gap: 1.8rem;
    border-bottom: 1px solid var(--border);
    margin-bottom: 2rem;
}

button[data-baseweb="tab"] {
    background: transparent !important;
    border: none !important;
    border-radius: 0 !important;
    color: var(--muted) !important;
    padding: 0.8rem 0 !important;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: var(--text) !important;
    border-bottom: 2px solid var(--accent) !important;
}

[data-testid="stDataFrame"] {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    overflow: hidden;
}

div[data-baseweb="select"] > div {
    background: var(--surface);
    border-color: var(--border);
    border-radius: 10px;
}

textarea {
    background: var(--surface) !important;
    border-color: var(--border) !important;
    border-radius: 10px !important;
}

.stDownloadButton button,
.stButton button {
    background: var(--text) !important;
    color: white !important;
    border: none !important;
    border-radius: 9px !important;
    padding: 0.62rem 1rem !important;
    font-weight: 550 !important;
}

.risk-card {
    background: var(--surface);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.25rem 1.35rem;
    margin: 1rem 0;
}

.risk-label {
    color: var(--accent);
    text-transform: uppercase;
    letter-spacing: 0.09em;
    font-size: 0.70rem;
    font-weight: 700;
    margin-bottom: 0.45rem;
}

.risk-title {
    color: var(--text);
    font-size: 1.08rem;
    font-weight: 600;
    margin-bottom: 0.35rem;
}

.risk-body {
    color: #68655F;
    font-size: 0.92rem;
    line-height: 1.55;
}

.recommendation {
    border-left: 3px solid var(--accent);
    padding: 0.15rem 0 0.15rem 1rem;
    margin: 1.3rem 0 1.8rem 0;
}

.recommendation-title {
    color: var(--text);
    font-size: 0.86rem;
    font-weight: 650;
    margin-bottom: 0.35rem;
}

.recommendation-body {
    color: #66635D;
    line-height: 1.55;
    font-size: 0.9rem;
}

.footer-note {
    color: #94918A;
    font-size: 0.76rem;
    margin-top: 1rem;
}

[data-testid="stDecoration"] {
    display: none;
}
</style>
""",
    unsafe_allow_html=True,
)

sample_csv = """supplier_name,country,product_type,annual_spend,lead_time_days
Seoul Apparel Co.,South Korea,Tops,18000,34
Moda Studio,Italy,Dresses,22000,42
Saigon Garment Works,Vietnam,Tops,30000,61
Saigon Garment Works,Vietnam,Dresses,21000,61
Istanbul Textile,Turkey,Outerwear,16000,38
Lisbon Knitwear,Portugal,Knitwear,12000,27
Guangzhou Accessories,China,Accessories,9000,48
Mexico Leather Works,Mexico,Bags,14000,31
"""

demo_df = pd.read_csv(StringIO(sample_csv))

st.sidebar.markdown("## Poros")
st.sidebar.caption("Boutique Tester · v0.1.1")

data_source = st.sidebar.radio(
    "Dataset",
    ["Use Demo Data", "Upload My Own CSV"],
)

st.sidebar.download_button(
    "Download sample CSV",
    data=sample_csv,
    file_name="poros_sample_supplier_data.csv",
    mime="text/csv",
)

st.sidebar.caption(
    "For this early test, avoid uploading confidential contracts, "
    "customer data, pricing agreements, or other sensitive information."
)

if data_source == "Use Demo Data":
    df = demo_df.copy()
else:
    uploaded_file = st.sidebar.file_uploader("Upload supplier CSV", type=["csv"])
    if uploaded_file is None:
        st.info("Upload a supplier CSV, or switch back to demo data.")
        st.stop()
    try:
        df = pd.read_csv(uploaded_file)
    except Exception:
        st.error("Poros could not read this file. Download the sample CSV and match its format.")
        st.stop()

required_columns = {"supplier_name", "country", "product_type"}
missing_columns = required_columns - set(df.columns)
if missing_columns:
    st.error("Your CSV is missing: " + ", ".join(sorted(missing_columns)))
    st.stop()

if "annual_spend" not in df.columns:
    df["annual_spend"] = 1
    spend_available = False
else:
    df["annual_spend"] = pd.to_numeric(df["annual_spend"], errors="coerce").fillna(0)
    spend_available = True

if "lead_time_days" not in df.columns:
    df["lead_time_days"] = pd.NA
else:
    df["lead_time_days"] = pd.to_numeric(df["lead_time_days"], errors="coerce")

for column in ["supplier_name", "country", "product_type"]:
    df[column] = df[column].astype(str).str.strip()

st.markdown(
    """
<div class="poros-header">
<div class="poros-brand">Poros</div>
<div class="poros-headline">Understand where your supply chain is exposed.</div>
<div class="poros-description">
A clearer view of supplier concentration, sourcing dependencies,
lead times, and disruption risk — built for independent fashion businesses.
</div>
</div>
""",
    unsafe_allow_html=True,
)

total_spend = df["annual_spend"].sum()
supplier_count = df["supplier_name"].nunique()
country_count = df["country"].nunique()
category_count = df["product_type"].nunique()
spend_text = f"${total_spend / 1000:.0f}K" if spend_available else str(len(df))
spend_label = "Spend represented" if spend_available else "Supplier records"

st.markdown('<div class="section-label">Network overview</div>', unsafe_allow_html=True)
st.markdown(
    f"""
<div class="network-summary">
<div class="summary-item"><div class="summary-value">{supplier_count}</div><div class="summary-label">Suppliers</div></div>
<div class="summary-item"><div class="summary-value">{country_count}</div><div class="summary-label">Countries</div></div>
<div class="summary-item"><div class="summary-value">{category_count}</div><div class="summary-label">Product categories</div></div>
<div class="summary-item"><div class="summary-value">{spend_text}</div><div class="summary-label">{spend_label}</div></div>
</div>
""",
    unsafe_allow_html=True,
)

network_tab, exposure_tab, scenario_tab, feedback_tab = st.tabs(["Network", "Exposure", "Scenario", "Feedback"])

with network_tab:
    st.markdown("## Your supplier network")
    cols = ["supplier_name", "country", "product_type"]
    if spend_available:
        cols.append("annual_spend")
    if df["lead_time_days"].notna().any():
        cols.append("lead_time_days")
    st.dataframe(df[cols], width="stretch", hide_index=True)

with exposure_tab:
    st.markdown("## Where your network is concentrated")
    if spend_available and total_spend > 0:
        country = df.groupby("country")["annual_spend"].sum().reset_index()
        country["spend_share"] = country["annual_spend"] / total_spend * 100
        country = country.sort_values("spend_share", ascending=False)

        supplier = df.groupby("supplier_name")["annual_spend"].sum().reset_index()
        supplier["spend_share"] = supplier["annual_spend"] / total_spend * 100
        supplier = supplier.sort_values("spend_share", ascending=False)

        top_country = country.iloc[0]
        top_supplier = supplier.iloc[0]

        c1, c2 = st.columns(2)
        with c1:
            st.markdown(
                f"""<div class="risk-card"><div class="risk-label">Country concentration</div>
                <div class="risk-title">{top_country['country']}</div>
                <div class="risk-body">{top_country['spend_share']:.1f}% of represented supplier spend.</div></div>""",
                unsafe_allow_html=True,
            )
        with c2:
            st.markdown(
                f"""<div class="risk-card"><div class="risk-label">Supplier concentration</div>
                <div class="risk-title">{top_supplier['supplier_name']}</div>
                <div class="risk-body">{top_supplier['spend_share']:.1f}% of represented supplier spend.</div></div>""",
                unsafe_allow_html=True,
            )

        st.markdown("### Country exposure")
        country_display = country.copy()
        country_display["annual_spend"] = country_display["annual_spend"].map(lambda x: f"${x:,.0f}")
        country_display["spend_share"] = country_display["spend_share"].map(lambda x: f"{x:.1f}%")
        st.dataframe(country_display, width="stretch", hide_index=True)

    if df["lead_time_days"].notna().any():
        st.markdown("### Lead-time watchlist")
        lead = df[df["lead_time_days"].notna()][
            ["supplier_name", "country", "product_type", "lead_time_days"]
        ].sort_values("lead_time_days", ascending=False)
        st.dataframe(lead, width="stretch", hide_index=True)

with scenario_tab:
    st.markdown("## Test a disruption")
    selected_country = st.selectbox(
        "Country to simulate",
        sorted(df["country"].dropna().unique()),
    )

    affected = df[df["country"] == selected_country]
    unaffected = df[df["country"] != selected_country]

    affected_suppliers = affected["supplier_name"].nunique()
    affected_products = affected["product_type"].nunique()

    if spend_available and total_spend > 0:
        spend_at_risk = affected["annual_spend"].sum()
        spend_at_risk_share = spend_at_risk / total_spend * 100
    else:
        spend_at_risk = None
        spend_at_risk_share = len(affected) / len(df) * 100

    st.markdown(
        f"""
<div class="network-summary">
<div class="summary-item"><div class="summary-value">{affected_suppliers}</div><div class="summary-label">Suppliers exposed</div></div>
<div class="summary-item"><div class="summary-value">{affected_products}</div><div class="summary-label">Categories exposed</div></div>
<div class="summary-item"><div class="summary-value">{spend_at_risk_share:.1f}%</div><div class="summary-label">Network exposure</div></div>
</div>
""",
        unsafe_allow_html=True,
    )

    st.markdown("### Affected suppliers")
    st.dataframe(affected[["supplier_name", "product_type"]], width="stretch", hide_index=True)

    affected_products_list = affected["product_type"].dropna().unique()
    alternatives = unaffected[unaffected["product_type"].isin(affected_products_list)]
    alternative_table = alternatives["country"].value_counts().reset_index()
    alternative_table.columns = ["country", "supplier_records"]

    st.markdown("### Possible alternative countries")
    if len(alternative_table) > 0:
        st.dataframe(alternative_table, width="stretch", hide_index=True)
    else:
        st.info("No alternative country for these product categories appears in the current dataset.")

    if spend_at_risk_share >= 35:
        recommendation = f"Prioritize a backup supplier or alternate sourcing country for products connected to {selected_country}."
    elif spend_at_risk_share >= 20:
        recommendation = f"Review backup options for your most important products sourced from {selected_country}."
    else:
        recommendation = "Continue monitoring this exposure while prioritizing larger dependencies first."

    st.markdown(
        f"""<div class="recommendation"><div class="recommendation-title">Recommended next step</div>
        <div class="recommendation-body">{recommendation}</div></div>""",
        unsafe_allow_html=True,
    )

with feedback_tab:
    st.markdown("## Help shape the next version")
    usefulness = st.select_slider(
        "Overall usefulness",
        options=["Not useful", "Slightly useful", "Useful", "Very useful", "Extremely useful"],
    )
    useful_part = st.text_area("What was most useful?")
    confusing = st.text_area("What felt confusing?")
    missing = st.text_area("What would Poros need to show for this to be useful to your business?")
    biggest_problem = st.text_area("What sourcing or supply-chain problem takes the most time today?")
    use_again = st.radio("Would you use Poros again?", ["Yes", "Maybe", "No"], horizontal=True)
    future_test = st.radio("Would you test a future version?", ["Yes", "Maybe", "No"], horizontal=True)

    feedback_text = f"""POROS BOUTIQUE TESTER FEEDBACK

Overall usefulness:
{usefulness}

Most useful:
{useful_part}

Confusing:
{confusing}

Missing:
{missing}

Biggest sourcing problem:
{biggest_problem}

Would use again:
{use_again}

Would test future version:
{future_test}
"""
    st.download_button(
        "Save feedback",
        data=feedback_text,
        file_name="poros_boutique_feedback.txt",
        mime="text/plain",
    )

st.markdown(
    '<div class="footer-note">Poros Boutique Tester · v0.1.1</div>',
    unsafe_allow_html=True,
)
