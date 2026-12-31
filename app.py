# import pandas as pd
# import numpy as np
# import streamlit as st
# import plotly.express as px



# campaigns = pd.read_csv("MarketEdge_Campaigns.csv")
# customers = pd.read_csv("MarketEdge_Customers.csv")
# channels = pd.read_csv("MarketEdge_Channels.csv")
# contacts = pd.read_csv("MarketEdge_ContactEvents.csv")
# purchases = pd.read_csv("MarketEdge_Purchases.csv")

# st.title("📚 MARKETING CAMPAIGN ANALYSIS")
# st.header("Total campaigns and custommer")

# st.write("Totel campaigns",len(campaigns))
# st.write("Totel customers",len(customers))

# st.divider()
# st.header("🏕️ campaigns Data")

# st.write("Total campaigns:", len(campaigns))

# st.dataframe(campaigns)

# st.divider()
# st.header("🛃 Customer Data")

# st.write("Total Customers:", len(customers))

# st.dataframe(customers)

# col1, col2,col3 = st.columns(3)

# with col1:
#     with st.container(border=True):
#          st.metric("Total campaigns:", len(campaigns))

# with col2:
#     with st.container(border=True):
#         st.metric("Total customers:", len(customers))

# with col3:
#   with st.container(border=True):
#       st.metric("Total Revenue", f"₹{campaigns['Revenue'].sum():.2f}")



# st.divider()
# st.header("🏆 Top 5 Campaigns by Revenue")

# top_five = purchases.groupby("Campaign_ID")["Revenue"].sum().sort_values(ascending=False).head(5)

# st.dataframe(top_five)

# st.divider()
# st.header("📊 Campaign-wise Customers Reached")

# campaign_customers = contacts.groupby("Campaign_ID")["Customer_ID"].nunique().reset_index()

# fig = px.bar(
#     campaign_customers,
#     x="Campaign_ID",
#     y="Customer_ID",
#     title="Customers Reached by Campaign",
#     labels={
#         "Campaign_ID": "Campaign",
#         "Customer_ID": "Number of Customers"
#     }
# )

# st.plotly_chart(fig, use_container_width=False)


# st.divider()
# st.header("📊 Customers Reached by Channel")

# channel_customers = contacts.groupby("Channel_Used")["Customer_ID"].nunique().reset_index()

# fig = px.bar(
#     channel_customers,
#     x="Channel_Used",
#     y="Customer_ID",
#     title="Total Customers Reached by Channel",
#     labels={
#         "Channel_ID": "Marketing Channel",
#         "Customer_ID": "Total Customers"
#     }
# )

# st.plotly_chart(fig, use_container_width=True)

# st.divider()
# st.header("Total Purchases Made Through Different Channels")

# channel_purchase = purchases.groupby("Channel_ID")["Purchase_ID"].nunique().reset_index()

# channel_purchase = channel_purchase.merge(channels, on="Channel_ID")

# fig = px.bar(
#     channel_purchase,
#     x="Channel_Used",
#     y="Purchase_ID",
#     title="Total Purchases Made Through Channels",
#     labels={
#         "Channel_Used": "Marketing Channel",
#         "Purchase_ID": "Total Number of Purchases"
#     }
# )

# st.plotly_chart(fig, use_container_width=True)




import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px


# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="MarketEdge Dashboard",
    page_icon="📊",
    layout="wide"
)


# -----------------------------------
# LOAD DATA
# -----------------------------------

campaigns = pd.read_csv("MarketEdge_Campaigns.csv")
customers = pd.read_csv("MarketEdge_Customers.csv")
channels = pd.read_csv("MarketEdge_Channels.csv")
contacts = pd.read_csv("MarketEdge_ContactEvents.csv")
purchases = pd.read_csv("MarketEdge_Purchases.csv")


# -----------------------------------
# CUSTOM CSS
# -----------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #0B1120;
    color: white;
}

h1, h2, h3 {
    color: #60A5FA !important;
}

div[data-testid="stMetric"] {
    background-color: #172554;
    border: 1px solid #2563EB;
    padding: 20px;
    border-radius: 15px;
}

section[data-testid="stSidebar"] {
    background-color: #111827;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #334155;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# -----------------------------------
# SIDEBAR
# -----------------------------------

st.sidebar.title("📊 MarketEdge")
st.sidebar.caption("Marketing Analytics Dashboard")

page = st.sidebar.radio(
    "Navigate Dashboard",
    [
        "Overview",
        "Campaign Data",
        "Customer Data",
        "Revenue Analysis",
        "Channel Analysis"
    ]
)

st.sidebar.divider()
st.sidebar.info("MarketEdge Marketing Dashboard")


# -----------------------------------
# DASHBOARD TITLE
# -----------------------------------

st.title("📚 MARKETING CAMPAIGN ANALYSIS")
st.caption("Campaign performance | Customer insights | Revenue analysis")


# -----------------------------------
# OVERVIEW
# -----------------------------------

if page == "Overview":

    st.header("📈 Business Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.metric("Total Campaigns", len(campaigns))

    with col2:
        with st.container(border=True):
            st.metric("Total Customers", len(customers))

    with col3:
        with st.container(border=True):
            st.metric(
                "Total Revenue",
                f"₹{purchases['Revenue'].sum():,.2f}"
            )

    st.divider()

    st.header("🏆 Top 5 Campaigns by Revenue")

    top_five = (
        purchases.groupby("Campaign_ID")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
        .reset_index()
    )

    st.dataframe(top_five, use_container_width=True)

    st.divider()

    st.header("📊 Campaign-wise Customers Reached")

    campaign_customers = (
        contacts.groupby("Campaign_ID")["Customer_ID"]
        .nunique()
        .reset_index()
    )

    fig = px.bar(
        campaign_customers,
        x="Campaign_ID",
        y="Customer_ID",
        title="Customers Reached by Campaign",
        labels={
            "Campaign_ID": "Campaign",
            "Customer_ID": "Number of Customers"
        },
        template="plotly_dark",
        color="Customer_ID",
        color_continuous_scale="Blues"
    )

    st.plotly_chart(fig, use_container_width=True)


# -----------------------------------
# CAMPAIGN DATA
# -----------------------------------

elif page == "Campaign Data":

    st.header("🏕️ Campaign Data")

    st.metric("Total Campaigns", len(campaigns))

    st.dataframe(campaigns, use_container_width=True)

    st.divider()

    st.header("Campaign Revenue")

    campaign_revenue = (
        purchases.groupby("Campaign_ID")["Revenue"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        campaign_revenue,
        x="Campaign_ID",
        y="Revenue",
        title="Revenue by Campaign",
        template="plotly_dark",
        color="Revenue",
        color_continuous_scale="Blues"
    )

    st.plotly_chart(fig, use_container_width=True)


# -----------------------------------
# CUSTOMER DATA
# -----------------------------------

elif page == "Customer Data":

    st.header("🛃 Customer Data")

    st.metric("Total Customers", len(customers))

    st.dataframe(customers, use_container_width=True)

    st.divider()

    st.header("Top 10 Customers by Revenue")

    customer_revenue = (
        purchases.groupby("Customer_ID")["Revenue"]
        .sum()
        .reset_index()
        .sort_values(by="Revenue", ascending=False)
        .head(10)
    )

    fig = px.bar(
        customer_revenue,
        x="Customer_ID",
        y="Revenue",
        title="Top 10 Customers by Purchase Revenue",
        template="plotly_dark",
        color="Revenue",
        color_continuous_scale="Blues"
    )

    st.plotly_chart(fig, use_container_width=True)


# -----------------------------------
# REVENUE ANALYSIS
# -----------------------------------

elif page == "Revenue Analysis":

    st.header("💰 Revenue Analysis")

    total_revenue = purchases["Revenue"].sum()

    total_purchases = purchases["Purchase_ID"].nunique()

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.metric("Total Revenue", f"₹{total_revenue:,.2f}")

    with col2:
        with st.container(border=True):
            st.metric("Total Purchases", total_purchases)

    st.divider()

    st.header("🏆 Top 5 Campaigns by Revenue")

    top_five = (
        purchases.groupby("Campaign_ID")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
        .reset_index()
    )

    fig = px.bar(
        top_five,
        x="Campaign_ID",
        y="Revenue",
        title="Top 5 Campaigns by Revenue",
        template="plotly_dark",
        color="Revenue",
        color_continuous_scale="Blues"
    )

    st.plotly_chart(fig, use_container_width=True)


# -----------------------------------
# CHANNEL ANALYSIS
# -----------------------------------

elif page == "Channel Analysis":

    st.header("📊 Channel Analysis")

    st.subheader("Customers Reached by Channel")

    channel_customers = (
        contacts.groupby("Channel_Used")["Customer_ID"]
        .nunique()
        .reset_index()
    )

    fig = px.bar(
        channel_customers,
        x="Channel_Used",
        y="Customer_ID",
        title="Total Customers Reached by Channel",
        labels={
            "Channel_Used": "Marketing Channel",
            "Customer_ID": "Total Customers"
        },
        template="plotly_dark",
        color="Customer_ID",
        color_continuous_scale="Blues"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    st.subheader("Total Purchases Made Through Different Channels")

    channel_purchase = (
        purchases.groupby("Channel_ID")["Purchase_ID"]
        .nunique()
        .reset_index()
    )

    channel_purchase = channel_purchase.merge(
        channels,
        on="Channel_ID"
    )

    fig = px.bar(
        channel_purchase,
        x="Channel_Used",
        y="Purchase_ID",
        title="Total Purchases Made Through Channels",
        labels={
            "Channel_Used": "Marketing Channel",
            "Purchase_ID": "Total Number of Purchases"
        },
        template="plotly_dark",
        color="Purchase_ID",
        color_continuous_scale="Blues"
    )

    st.plotly_chart(fig, use_container_width=True)


# -----------------------------------
# FOOTER
# -----------------------------------

st.sidebar.divider()
st.sidebar.caption("Built with Python, Pandas, Plotly & Streamlit")
