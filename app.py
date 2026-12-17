
import streamlit as st
import pandas as pd
import plotly.express as px
import os
def candy_decoration(items):
    html = f"""
    <div style="
        display:flex;
        justify-content:center;
        gap:25px;
        padding:12px;
        margin:12px 0;
        background:linear-gradient(100deg,#FFF0D9,#E9DFFF,#DDF2E5);
        border-radius:18px;
        font-size:30px;
    ">
        {items}
    </div>
    """
    st.markdown(html, unsafe_allow_html=True)

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------
st.set_page_config(
    page_title="Nassau Candy | Optimization",
    page_icon="🍬",
    layout="wide"
)

# --------------------------------
# CUSTOM STYLE
# --------------------------------

# --------------------------------
# CANDY WONDERLAND CUSTOM STYLE
# --------------------------------

st.markdown("""
<style>
.stApp {
    background: #FFF8EE;
    color: #493B52;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg, #E9DFFF, #F8DCEB, #DDEBFA
    );
    border-right: 1px solid #D8C8E9;
}

h1, h2, h3 {
    color: #62447C !important;
    font-family: 'Trebuchet MS', sans-serif;
    font-weight: 800;
}

div[data-testid="stMetric"] {
    background: linear-gradient(135deg, #FFFFFF, #E9DFFF);
    border: 1px solid #D7C5EF;
    border-radius: 18px;
    padding: 20px;
    box-shadow: 0 5px 14px rgba(100, 75, 120, 0.10);
}

div[data-testid="stMetricValue"] {
    color: #62447C;
    font-weight: 800;
}

.stButton > button {
    background: linear-gradient(90deg, #A78BDB, #83BFA3);
    color: white;
    border: none;
    border-radius: 12px;
    font-weight: bold;
}

div[data-baseweb="select"] > div {
    background-color: white;
    border-radius: 12px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #DCCCEB;
    border-radius: 14px;
}

hr {
    border-color: #E5D8E9;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------
# LOAD DATA
# --------------------------------
DATA_PATH = os.path.join(
    os.path.dirname(__file__),
    "processed_data",
    "nassau_optimized_data_corrected.csv"
)

@st.cache_data
def load_data(path):
    data = pd.read_csv(path)

    for col in ["Sales", "Gross Profit", "Units",
                "Current Factory Distance (km)",
                "Recommended Distance (km)"]:
        if col in data.columns:
            data[col] = pd.to_numeric(
                data[col], errors="coerce"
            )

    return data


try:
    df = load_data(DATA_PATH)
except Exception as e:
    st.error(f"Unable to load dataset: {e}")
    st.stop()


# --------------------------------
# LOAD PRODUCT RECOMMENDATIONS
# --------------------------------

RECOMMENDATION_PATH = os.path.join(
    os.path.dirname(__file__),
    "processed_data",
    "product_recommendations.csv"
)

@st.cache_data
def load_recommendations(path):
    return pd.read_csv(path)

try:
    recommendations = load_recommendations(
        RECOMMENDATION_PATH
    )
except Exception as e:
    st.error(f"Unable to load recommendations: {e}")
    st.stop()

# --------------------------------
# LOAD OPTIMIZATION SUMMARY
# --------------------------------

SUMMARY_PATH = os.path.join(
    os.path.dirname(__file__),
    "processed_data",
    "optimization_summary.csv"
)

@st.cache_data
def load_optimization_summary(path):
    return pd.read_csv(path)

try:
    summary_df = load_optimization_summary(SUMMARY_PATH)
    summary_values = dict(
        zip(summary_df["Metric"], summary_df["Value"])
    )
except Exception as e:
    st.error(f"Unable to load optimization summary: {e}")
    st.stop()

potential_improvement = float(
    summary_values["Potential Improvement (%)"]
)

valid_order_records = int(
    summary_values["Valid Order Records"]
)



# --------------------------------
# HEADER
# --------------------------------
st.title("🍬 Nassau Candy Optimization System")

st.markdown(
    "#### Factory Reallocation & Shipping Optimization Platform"
)

st.caption(
    "Data-driven factory performance, distance analysis "
    "and decision support."
)

st.divider()

# --------------------------------
# CANDY & FRUIT ILLUSTRATION STRIP
# --------------------------------

st.markdown("""
<style>
.candy-strip {
    display: flex;
    justify-content: space-around;
    align-items: center;
    background: linear-gradient(
        110deg, #FFF0D9, #EDE2FF, #DDF3E5, #FFE6D6
    );
    border: 2px solid #E8D9ED;
    border-radius: 22px;
    padding: 18px 8px;
    margin: 15px 0 25px 0;
    box-shadow: 0 5px 15px rgba(100, 75, 120, 0.10);
}

.candy-item {
    font-size: 42px;
    text-align: center;
    transition: transform 0.25s ease;
}

.candy-item:hover {
    transform: translateY(-8px) rotate(-8deg);
}

.candy-caption {
    font-size: 11px;
    color: #72547E;
    font-weight: bold;
    text-align: center;
}
</style>

<div class="candy-strip">
    <div>
        <div class="candy-item">🍭</div>
        <div class="candy-caption">Lollipops</div>
    </div>
    <div>
        <div class="candy-item">🍓</div>
        <div class="candy-caption">Fresh Fruits</div>
    </div>
    <div>
        <div class="candy-item">🍫</div>
        <div class="candy-caption">Chocolate</div>
    </div>
    <div>
        <div class="candy-item">🧁</div>
        <div class="candy-caption">Cupcakes</div>
    </div>
    <div>
        <div class="candy-item">🍬</div>
        <div class="candy-caption">Sweet Treats</div>
    </div>
    <div>
        <div class="candy-item">🍒</div>
        <div class="candy-caption">Cherries</div>
    </div>
    <div>
        <div class="candy-item">🍩</div>
        <div class="candy-caption">Donuts</div>
    </div>
</div>
""", unsafe_allow_html=True)


# --------------------------------
# SIDEBAR FILTERS
# --------------------------------
st.sidebar.title("⚙️ Dashboard Controls")

products = sorted(df["Product Name"].dropna().unique())
regions = sorted(df["Region"].dropna().unique())
shipping_modes = sorted(df["Ship Mode"].dropna().unique())

selected_products = st.sidebar.multiselect(
    "Select Products",
    products,
    default=products
)

selected_regions = st.sidebar.multiselect(
    "Select Regions",
    regions,
    default=regions
)

selected_modes = st.sidebar.multiselect(
    "Select Shipping Modes",
    shipping_modes,
    default=shipping_modes
)

priority = st.sidebar.selectbox(
    "Analysis Priority",
    ["Profit Priority", "Speed Priority"]
)

# --------------------------------
# FILTER DATA
# --------------------------------
filtered = df[
    df["Product Name"].isin(selected_products)
    & df["Region"].isin(selected_regions)
    & df["Ship Mode"].isin(selected_modes)
].copy()

if filtered.empty:
    st.warning("No records match the selected filters.")
    st.stop()

# --------------------------------
# KPI SECTION
# --------------------------------
st.subheader("📊 Executive Overview")

total_records = len(filtered)
total_sales = filtered["Sales"].sum()
total_profit = filtered["Gross Profit"].sum()
total_units = filtered["Units"].sum()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Order Records", f"{total_records:,}")
c2.metric("Total Sales", f"${total_sales:,.2f}")
c3.metric("Gross Profit", f"${total_profit:,.2f}")
c4.metric("Total Units", f"{total_units:,.0f}")

st.divider()

# --------------------------------
# FACTORY PERFORMANCE
# --------------------------------
st.subheader("🏭 Factory Performance")

# Keep missing assignments visible
filtered["Factory Display"] = (
    filtered["Recommended Factory"].fillna("Unassigned")
)

factory_summary = filtered.groupby(
    "Factory Display"
).agg(
    Order_Records=("Order ID", "count"),
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Gross Profit", "sum"),
    Total_Units=("Units", "sum"),
    Average_Distance=("Recommended Distance (km)", "mean")
).reset_index()

if priority == "Profit Priority":
    factory_summary = factory_summary.sort_values(
        "Total_Profit", ascending=False
    )
else:
    factory_summary = factory_summary.sort_values(
        "Average_Distance", ascending=True,
        na_position="last"
    )

left, right = st.columns(2)

with left:
    fig_profit = px.bar(
        factory_summary,
        x="Factory Display",
        y="Total_Profit",
        color="Factory Display",
        title="Gross Profit by Factory",
        template="plotly_dark"
    )
    st.plotly_chart(fig_profit, use_container_width=True)

with right:
    fig_orders = px.bar(
        factory_summary,
        x="Factory Display",
        y="Order_Records",
        color="Factory Display",
        title="Order Records by Factory",
        template="plotly_dark"
    )
    st.plotly_chart(fig_orders, use_container_width=True)

st.dataframe(
    factory_summary,
    use_container_width=True,
    hide_index=True
)

# --------------------------------
# PRODUCT ANALYSIS
# --------------------------------
st.divider()
st.subheader("🍭 Product Analysis")

product_summary = filtered.groupby(
    "Product Name"
).agg(
    Sales=("Sales", "sum"),
    Profit=("Gross Profit", "sum"),
    Units=("Units", "sum")
).reset_index()

fig_product = px.bar(
    product_summary.sort_values("Sales", ascending=False),
    x="Product Name",
    y="Sales",
    color="Profit",
    title="Product Sales and Profit Analysis",
    template="plotly_dark"
)

st.plotly_chart(fig_product, use_container_width=True)

# --------------------------------
# DISTANCE ANALYSIS
# --------------------------------
st.divider()
st.subheader("🚚 Shipping Distance Analysis")

distance_available = filtered.dropna(
    subset=[
        "Current Factory Distance (km)",
        "Recommended Distance (km)"
    ]
).copy()

if not distance_available.empty:

    current_distance = distance_available[
        "Current Factory Distance (km)"
    ].mean()

    recommended_distance = distance_available[
        "Recommended Distance (km)"
    ].mean()

    d1, d2, d3 = st.columns(3)

    d1.metric(
        "Average Current Distance",
        f"{current_distance:,.2f} km"
    )

    d2.metric(
        "Average Recommended Distance",
        f"{recommended_distance:,.2f} km"
    )

    d3.metric(
        "Average Difference",
        f"{current_distance - recommended_distance:,.2f} km"
    )

    distance_chart = pd.DataFrame({
        "Scenario": ["Current", "Product-Compatible Recommendation"],
        "Average Distance": [
            current_distance,
            recommended_distance
        ]
    })

    fig_distance = px.bar(
        distance_chart,
        x="Scenario",
        y="Average Distance",
        color="Scenario",
        title="Average Distance Comparison",
        template="plotly_dark"
    )

    st.plotly_chart(fig_distance, use_container_width=True)

else:
    st.info("Distance data is not available for the selected filters.")

# --------------------------------
# --------------------------------

# PRODUCT-WISE FACTORY RECOMMENDATIONS
# --------------------------------

st.divider()
st.header("🍬 Product-Wise Factory Recommendations")

st.write(
    "Explore geographically closer factory candidates "
    "for each candy product."
)

display_columns = [
    "Product Name",
    "Current_Factory",
    "Geographic Candidate",
    "Current_Average_Distance_KM",
    "Candidate_Average_Distance_KM",
    "Potential_Reduction_KM",
    "Improvement_Percent"
]

available_columns = [
    col for col in display_columns
    if col in recommendations.columns
]

st.dataframe(
    recommendations[available_columns].round(2),
    use_container_width=True,
    hide_index=True
)

# Interactive product selector
selected_recommendation = st.selectbox(
    "Select a product to explore",
    sorted(recommendations["Product Name"].dropna().unique()),
    key="recommendation_product"
)

selected_data = recommendations[
    recommendations["Product Name"] == selected_recommendation
].iloc[0]

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Current Factory",
        selected_data["Current_Factory"]
    )

with col2:
    st.metric(
        "Geographic Candidate",
        selected_data["Geographic Candidate"]
    )

with col3:
    st.metric(
        "Potential Distance Reduction",
        f"{selected_data['Potential_Reduction_KM']:,.2f} km"
    )

st.caption(
    "Geographic candidates are based on average straight-line "
    "distances. Production capacity, factory compatibility, "
    "road routes and actual shipping costs are not yet verified."
)
# Product-wise distance comparison chart
st.subheader("📍 Product-Wise Distance Comparison")

distance_chart_data = recommendations[
    [
        "Product Name",
        "Current_Average_Distance_KM",
        "Candidate_Average_Distance_KM"
    ]
].melt(
    id_vars="Product Name",
    var_name="Factory Scenario",
    value_name="Average Distance (KM)"
)

distance_chart_data["Factory Scenario"] = (
    distance_chart_data["Factory Scenario"].map({
        "Current_Average_Distance_KM": "Current Factory",
        "Candidate_Average_Distance_KM": "Geographic Candidate"
    })
)

fig_recommendations = px.bar(
    distance_chart_data,
    x="Product Name",
    y="Average Distance (KM)",
    color="Factory Scenario",
    barmode="group",
    title="Current vs Geographic Candidate Distance by Product",
    template="plotly_dark"
)

fig_recommendations.update_layout(
    xaxis_tickangle=-45,
    title_x=0.5
)

st.plotly_chart(
    fig_recommendations,
    use_container_width=True
)
# WHAT-IF ANALYSIS

# --------------------------------
# FACTORY RECOMMENDATION SIMULATOR
# --------------------------------
st.divider()
st.subheader("🏭 Factory Recommendation Simulator")

product_list = sorted(
    filtered["Product Name"].dropna().unique()
)

selected_product = st.selectbox(
    "Choose a candy product",
    product_list,
    key="simulator_product"
)

product_data = filtered[
    filtered["Product Name"] == selected_product
]

current_factory = product_data["Current Factory"].mode()
recommended_factory = product_data["Recommended Factory"].mode()

col1, col2 = st.columns(2)

with col1:
    st.markdown("**Current Factory**")
    st.info(
        current_factory.iloc[0]
        if not current_factory.empty
        else "Not available"
    )

with col2:
    st.markdown("**Product-Compatible Factory**")
    st.success(
        recommended_factory.iloc[0]
        if not recommended_factory.empty
        else "No recommendation available"
    )

st.caption(
    "The recommendation follows the product-factory mapping "
    "used in this project. It is not an independent capacity "
    "or production feasibility assessment."
)

# --------------------------------
st.divider()
st.subheader("🔬 What-If Scenario Analysis")

st.write(
    "Explore a hypothetical change in average shipping distance. "
    "This is a scenario estimate, not a measured cost saving."
)

reduction = st.slider(
    "Hypothetical distance reduction (%)",
    min_value=0,
    max_value=50,
    value=10
)

if not distance_available.empty:

    baseline = distance_available[
        "Current Factory Distance (km)"
    ].mean()

    hypothetical = baseline * (1 - reduction / 100)

    w1, w2 = st.columns(2)

    w1.metric(
        "Baseline Average Distance",
        f"{baseline:,.2f} km"
    )

    w2.metric(
        "Hypothetical Average Distance",
        f"{hypothetical:,.2f} km",
        delta=f"-{reduction}%"
    )

    st.caption(
        "This slider illustrates a hypothetical scenario. "
        "It does not change factory assignments or calculate "
        "verified transportation savings."
    )

# --------------------------------

# --------------------------------
# RISK & IMPACT PANEL
# --------------------------------

st.divider()
st.header("⚠️ Risk & Impact Assessment")

st.write(
    "This panel highlights the potential business impact "
    "and limitations of the geographic factory recommendation model."
)

# Project impact metrics
impact1, impact2, impact3 = st.columns(3)


impact1.metric(
    "Potential Distance Reduction",
    f"{potential_improvement:.2f}%"
)

impact2.metric(
    "Orders Analysed",
    f"{valid_order_records:,}"
)

impact3.metric(
    "Factories Considered",
    "5"
)


st.subheader("Potential Business Benefits")

st.markdown("""
- Potential reduction in customer-to-factory straight-line distance.
- Better geographic understanding of factory allocation.
- Data-supported comparison of alternative factory assignments.
- Improved visibility into product-level distribution opportunities.
""")

st.subheader("Operational Risks & Limitations")

risk_data = pd.DataFrame({
    "Risk": [
        "Factory Capacity",
        "Production Compatibility",
        "Road Distance",
        "Transportation Cost",
        "Data Coverage"
    ],
    "Current Limitation": [
        "Factory production capacity is unavailable.",
        "Alternative production feasibility is not verified.",
        "Distances are straight-line estimates.",
        "Actual transportation costs are unavailable.",
        "Some customer locations have missing coordinates."
    ],
    "Recommended Action": [
        "Collect factory capacity data.",
        "Validate product-factory compatibility.",
        "Use road-network routing data.",
        "Collect shipping cost information.",
        "Improve location data coverage."
    ]
})

st.dataframe(
    risk_data,
    use_container_width=True,
    hide_index=True
)

st.caption(
    "All impacts are potential geographic planning benefits, "
    "not verified financial or operational savings."
)

# DATA QUALITY
# --------------------------------
st.divider()
st.subheader("🔎 Data Quality & Coverage")

unassigned = filtered[
    filtered["Recommended Factory"].isna()
]

q1, q2 = st.columns(2)

q1.metric(
    "Records with no factory recommendation",
    f"{len(unassigned):,}"
)

q2.metric(
    "Records with a factory recommendation",
    f"{len(filtered) - len(unassigned):,}"
)

st.dataframe(
    filtered.head(100),
    use_container_width=True
)

# --------------------------------
# FOOTER
# --------------------------------
st.divider()

st.caption(
    "Nassau Candy Distributor | Factory Optimization "
    "Decision Support System | Developed using Python and Streamlit"
)
