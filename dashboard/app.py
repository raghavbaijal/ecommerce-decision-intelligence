import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os


st.set_page_config(
    page_title="E-commerce Decision Intelligence",
    page_icon="📊",
    layout="wide"
)


st.markdown("""
<style>

.main {
    padding-top: 1rem;
}

.metric-card {
    background-color: #1f2937;
    padding: 20px;
    border-radius: 12px;
    text-align: center;
}

.section-title {
    font-size: 25px;
    font-weight: 600;
    margin-top: 25px;
    margin-bottom: 15px;
}

.insight-box {
    padding: 18px;
    border-radius: 10px;
    background-color: #1f2937;
    margin-bottom: 10px;
}

div[data-testid="stMetricValue"] {
    font-size: 1.7rem;
}

</style>
""", unsafe_allow_html=True)

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

NOTEBOOKS_DIR = os.path.join(
    BASE_DIR,
    "notebooks"
)

DATA_DIR = os.path.join(
    BASE_DIR,
    "data"
)

RAW_DIR = os.path.join(
    DATA_DIR,
    "raw"
)

CLEANED_DIR = os.path.join(
    DATA_DIR,
    "cleaned"
)


@st.cache_data
def load_csv(path):
    return pd.read_csv(path)


@st.cache_data
def load_data():

    master = pd.read_pickle(
        os.path.join(
            NOTEBOOKS_DIR,
            "master.pkl"
        )
    )

    order_revenue = pd.read_pickle(
        os.path.join(
            NOTEBOOKS_DIR,
            "order_revenue.pkl"
        )
    )

    payment_data = pd.read_pickle(
        os.path.join(
            NOTEBOOKS_DIR,
            "payment_data.pkl"
        )
    )

    return master, order_revenue, payment_data


master, order_revenue, payment_data = load_data()

master = master.merge(
    order_revenue[["order_id", "payment_value"]],
    on="order_id",
    how="left"
)

master["payment_value"] = pd.to_numeric(
    master["payment_value"],
    errors="coerce"
)

order_revenue["payment_value"] = pd.to_numeric(
    order_revenue["payment_value"],
    errors="coerce"
)

payment_data["payment_value"] = pd.to_numeric(
    payment_data["payment_value"],
    errors="coerce"
)


st.sidebar.title("📊 Dashboard")

st.sidebar.markdown(
    "### E-commerce Decision Intelligence"
)

page = st.sidebar.radio(
    "Navigate",
    [
        "Executive Overview",
        "Customer Analysis",
        "Geographic Performance",
        "Payment Analysis",
        "Product Categories",
        "Seller Performance",
        "Delivery Performance",
        "Business Recommendations"
    ]
)


total_orders = master["order_id"].nunique()

total_customers = master[
    "customer_unique_id"
].nunique()

total_revenue = order_revenue[
    "payment_value"
].sum()

average_order_value = (
    total_revenue /
    total_orders
)



if page == "Executive Overview":

    st.title("E-commerce Decision Intelligence")

    st.markdown(
        "### Executive Business Performance Overview"
    )

    st.markdown("---")


    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Orders",
        f"{total_orders:,}"
    )

    col2.metric(
        "Total Customers",
        f"{total_customers:,}"
    )

    col3.metric(
        "Total Revenue",
        f"R$ {total_revenue:,.2f}"
    )

    col4.metric(
        "Average Order Value",
        f"R$ {average_order_value:,.2f}"
    )

    st.markdown("---")

    st.subheader("Revenue by State")

    state_revenue = (
        master
        .groupby("customer_state")["payment_value"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    fig, ax = plt.subplots(
        figsize=(10, 5)
    )

    state_revenue.sort_values().plot(
        kind="barh",
        ax=ax
    )

    ax.set_xlabel("Revenue (R$)")
    ax.set_ylabel("State")
    ax.set_title(
        "Top 10 States by Revenue"
    )

    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    if "product_category_name" in master.columns:

        st.subheader("🛍️ Top Product Categories")

        category_revenue = (
            master
            .groupby(
                "product_category_name"
            )["payment_value"]
            .sum()
            .sort_values(
                ascending=False
            )
            .head(10)
        )

        fig, ax = plt.subplots(
            figsize=(10, 5)
        )

        category_revenue.sort_values().plot(
            kind="barh",
            ax=ax
        )

        ax.set_xlabel(
            "Revenue (R$)"
        )

        ax.set_ylabel(
            "Category"
        )

        ax.set_title(
            "Top 10 Product Categories by Revenue"
        )

        plt.tight_layout()

        st.pyplot(fig)
        plt.close(fig)


elif page == "Customer Analysis":

    st.title("Customer Analysis")

    st.markdown(
        "### Customer retention and revenue concentration"
    )


    customer_orders = (
        master
        .groupby(
            "customer_unique_id"
        )["order_id"]
        .nunique()
    )

    total_customer_count = (
        customer_orders.shape[0]
    )

    repeat_customers = (
        customer_orders[
            customer_orders > 1
        ].shape[0]
    )

    one_time_customers = (
        customer_orders[
            customer_orders == 1
        ].shape[0]
    )

    repeat_rate = (
        repeat_customers /
        total_customer_count *
        100
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Customers",
        f"{total_customer_count:,}"
    )

    col2.metric(
        "Repeat Customers",
        f"{repeat_customers:,}"
    )

    col3.metric(
        "One-time Customers",
        f"{one_time_customers:,}"
    )

    col4.metric(
        "Repeat Customer Rate",
        f"{repeat_rate:.2f}%"
    )

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:

        customer_type = pd.Series(
            {
                "One-time": one_time_customers,
                "Repeat": repeat_customers
            }
        )

        fig, ax = plt.subplots(
            figsize=(7, 5)
        )

        customer_type.plot(
            kind="bar",
            ax=ax
        )

        ax.set_title(
            "Customer Type Distribution"
        )

        ax.set_ylabel(
            "Number of Customers"
        )

        plt.tight_layout()

        st.pyplot(fig)
        plt.close(fig)

    with col2:

        customer_revenue = (
            master
            .groupby(
                "customer_unique_id"
            )["payment_value"]
            .sum()
            .sort_values(
                ascending=False
            )
        )

        top_10_count = max(
            1,
            int(
                len(customer_revenue) * 0.10
            )
        )

        top_10_revenue = (
            customer_revenue
            .head(top_10_count)
            .sum()
        )

        revenue_share = (
            top_10_revenue /
            customer_revenue.sum() *
            100
        )

        st.metric(
            "Top 10% Customer Revenue Share",
            f"{revenue_share:.2f}%"
        )

        st.info(
            "A small group of high-value customers "
            "contributes a significant portion of revenue. "
            "These customers are important targets for "
            "retention and loyalty programs."
        )


elif page == "Geographic Performance":

    st.title("Geographic Performance")

    st.markdown(
        "### State-level revenue and order performance"
    )

    state_summary = (
        master
        .groupby("customer_state")
        .agg(
            Revenue=(
                "payment_value",
                "sum"
            ),
            Orders=(
                "order_id",
                "nunique"
            ),
            Customers=(
                "customer_unique_id",
                "nunique"
            )
        )
        .sort_values(
            "Revenue",
            ascending=False
        )
    )

    top_state = state_summary.index[0]

    top_state_revenue = (
        state_summary.iloc[0]["Revenue"]
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Top Revenue State",
        top_state
    )

    col2.metric(
        "Top State Revenue",
        f"R$ {top_state_revenue:,.2f}"
    )

    col3.metric(
        "States Covered",
        f"{len(state_summary)}"
    )

    st.markdown("---")

    st.subheader(
        "Top 10 States by Revenue"
    )

    fig, ax = plt.subplots(
        figsize=(10, 5)
    )

    state_summary[
        "Revenue"
    ].head(10).sort_values().plot(
        kind="barh",
        ax=ax
    )

    ax.set_xlabel(
        "Revenue (R$)"
    )

    ax.set_ylabel(
        "State"
    )

    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.subheader(
        "State Performance Table"
    )

    st.dataframe(
        state_summary.head(15),
        width="stretch"
    )

elif page == "Payment Analysis":

    st.title("Payment Analysis")

    st.markdown(
        "### Payment method usage and revenue contribution"
    )

    payment_counts = (
        payment_data[
            "payment_type"
        ]
        .value_counts()
    )

    payment_revenue = (
        payment_data
        .groupby(
            "payment_type"
        )["payment_value"]
        .sum()
        .sort_values(
            ascending=False
        )
    )

    payment_average = (
        payment_data
        .groupby(
            "payment_type"
        )["payment_value"]
        .mean()
        .sort_values(
            ascending=False
        )
    )

    most_used = payment_counts.index[0]

    highest_revenue = (
        payment_revenue.index[0]
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Most Used Payment",
        most_used
    )

    col2.metric(
        "Highest Revenue Method",
        highest_revenue
    )

    col3.metric(
        "Payment Records",
        f"{len(payment_data):,}"
    )

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:

        fig, ax = plt.subplots(
            figsize=(8, 5)
        )

        payment_counts.plot(
            kind="bar",
            ax=ax
        )

        ax.set_title(
            "Payment Method Usage"
        )

        ax.set_ylabel(
            "Number of Payments"
        )

        plt.xticks(
            rotation=30
        )

        plt.tight_layout()

        st.pyplot(fig)
        plt.close(fig)

    with col2:

        fig, ax = plt.subplots(
            figsize=(8, 5)
        )

        payment_revenue.plot(
            kind="bar",
            ax=ax
        )

        ax.set_title(
            "Revenue by Payment Method"
        )

        ax.set_ylabel(
            "Revenue (R$)"
        )

        plt.xticks(
            rotation=30
        )

        plt.tight_layout()

        st.pyplot(fig)
        plt.close(fig)

    st.subheader(
        "Average Payment Value"
    )

    st.dataframe(
        payment_average.round(2),
        width="stretch"
    )


elif page == "Product Categories":

    st.title("Product Categories")

    st.markdown(
        "### Category-level sales value and volume performance"
    )

    order_items = load_csv(
        os.path.join(RAW_DIR, "olist_order_items_dataset.csv")
    )

    products = load_csv(
        os.path.join(CLEANED_DIR, "products_cleaned.csv")
    )

    products = products[
        ["product_id", "product_category_name"]
    ].drop_duplicates()

    category_data = order_items.merge(
        products,
        on="product_id",
        how="left"
    )

    category_data["price"] = pd.to_numeric(
        category_data["price"],
        errors="coerce"
    ).fillna(0)

    category_data["freight_value"] = pd.to_numeric(
        category_data["freight_value"],
        errors="coerce"
    ).fillna(0)

    category_data["sales_value"] = (
        category_data["price"] +
        category_data["freight_value"]
    )

    category_summary = (
        category_data
        .groupby("product_category_name")
        .agg(
            Revenue=("sales_value", "sum"),
            Orders=("order_id", "nunique"),
            Items_Sold=("order_id", "count")
        )
        .sort_values("Revenue", ascending=False)
    )

    category_summary = category_summary[
        category_summary.index.notna()
    ]

    top_category = category_summary.index[0]

    top_category_revenue = (
        category_summary.iloc[0]["Revenue"]
    )
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Top Revenue Category",
        top_category
    )

    col2.metric(
        "Top Category Revenue",
        f"R$ {top_category_revenue:,.2f}"
    )

    col3.metric(
        "Total Categories",
        f"{len(category_summary):,}"
    )

    st.markdown("---")

    st.subheader("Top 10 Categories by Sales Value")

    fig, ax = plt.subplots(figsize=(10, 6))

    (
        category_summary["Revenue"]
        .head(10)
        .sort_values()
        .plot(
            kind="barh",
            ax=ax
        )
    )

    ax.set_xlabel("Sales Value (R$)")
    ax.set_ylabel("Product Category")
    ax.set_title("Top 10 Product Categories")

    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.subheader("Category Performance")

    category_table = category_summary.head(10).copy()

    category_table["Revenue"] = (
        category_table["Revenue"].round(2)
    )

    st.dataframe(
        category_table,
        width="stretch"
    )



elif page == "Seller Performance":

    st.title("Seller Performance")

    st.markdown(
        "### Seller-level revenue and order volume performance"
    )

    seller_data = load_csv(
        os.path.join(RAW_DIR, "olist_order_items_dataset.csv")
    )

    seller_data["seller_revenue"] = (
        pd.to_numeric(seller_data["price"], errors="coerce").fillna(0)
        + pd.to_numeric(seller_data["freight_value"], errors="coerce").fillna(0)
    )

    seller_summary = (
        seller_data
        .groupby("seller_id")
        .agg(
            Revenue=("seller_revenue", "sum"),
            Orders=("order_id", "nunique")
        )
        .sort_values("Revenue", ascending=False)
    )

    top_seller = seller_summary.index[0]
    top_seller_revenue = seller_summary.iloc[0]["Revenue"]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Sellers",
        f"{len(seller_summary):,}"
    )

    col2.metric(
        "Top Seller",
        top_seller
    )

    col3.metric(
        "Top Seller Revenue",
        f"R$ {top_seller_revenue:,.2f}"
    )

    st.markdown("---")

    st.subheader("Top 10 Sellers by Revenue")

    fig, ax = plt.subplots(figsize=(10, 6))

    (
        seller_summary["Revenue"]
        .head(10)
        .sort_values()
        .plot(
            kind="barh",
            ax=ax
        )
    )

    ax.set_xlabel("Revenue (R$)")
    ax.set_ylabel("Seller ID")
    ax.set_title("Top 10 Sellers by Revenue")

    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)
    st.subheader("Top Sellers")

    top_sellers_table = seller_summary.head(10).copy()

    top_sellers_table["Revenue"] = top_sellers_table["Revenue"].round(2)

    st.dataframe(
        top_sellers_table,
        width="stretch"
    )


elif page == "Delivery Performance":

    st.title(" Delivery Performance")

    st.markdown(
        "### Order delivery and fulfillment performance"
    )

    date_columns = [
        "order_purchase_timestamp",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]

    available_dates = [
        col
        for col in date_columns
        if col in master.columns
    ]

    if len(available_dates) >= 2:

        for col in available_dates:
            master[col] = pd.to_datetime(
                master[col],
                errors="coerce"
            )

        purchase_col = (
            "order_purchase_timestamp"
        )

        delivered_col = (
            "order_delivered_customer_date"
        )

        estimated_col = (
            "order_estimated_delivery_date"
        )

        master["delivery_days"] = (
            (
                master[delivered_col]
                - master[purchase_col]
            )
            .dt.total_seconds()
            / 86400
        )

        master["delivery_delay"] = (
            (
                master[delivered_col]
                - master[estimated_col]
            )
            .dt.total_seconds()
            / 86400
        )

        average_delivery = (
            master["delivery_days"]
            .dropna()
            .mean()
        )

        late_orders = (
            master[
                "delivery_delay"
            ] > 0
        ).sum()

        delivered_orders = (
            master[
                "delivery_delay"
            ].notna()
        ).sum()

        late_rate = (
            late_orders /
            delivered_orders *
            100
            if delivered_orders > 0
            else 0
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Average Delivery Time",
            f"{average_delivery:.1f} days"
        )

        col2.metric(
            "Late Orders",
            f"{late_orders:,}"
        )

        col3.metric(
            "Late Delivery Rate",
            f"{late_rate:.2f}%"
        )

        st.markdown("---")

        delivery_distribution = (
            master[
                "delivery_days"
            ]
            .dropna()
        )

        fig, ax = plt.subplots(
            figsize=(10, 5)
        )

        ax.hist(
            delivery_distribution,
            bins=30
        )

        ax.set_xlabel(
            "Delivery Time (Days)"
        )

        ax.set_ylabel(
            "Number of Orders"
        )

        ax.set_title(
            "Delivery Time Distribution"
        )

        plt.tight_layout()

        st.pyplot(fig)
        plt.close(fig)

    else:

        st.warning(
            "Delivery date information is not available "
            "in the current dataset."
        )

elif page == "Business Recommendations":

    st.title(" Business Recommendations")

    st.markdown(
        "### Data-driven actions for improving business performance"
    )


    customer_orders = (
        master
        .groupby(
            "customer_unique_id"
        )["order_id"]
        .nunique()
    )

    repeat_rate = (
        (
            customer_orders > 1
        ).sum()
        /
        len(customer_orders)
        *
        100
    )

    st.markdown(
        '<div class="insight-box">'
        '<h3>👥 Customer Retention</h3>'
        f'<p>The repeat customer rate is '
        f'<b>{repeat_rate:.2f}%</b>. '
        'The business should focus on loyalty programs, '
        'personalized offers and post-purchase engagement '
        'to convert one-time customers into repeat buyers.</p>'
        '</div>',
        unsafe_allow_html=True
    )


    state_revenue = (
        master
        .groupby(
            "customer_state"
        )["payment_value"]
        .sum()
        .sort_values(
            ascending=False
        )
    )

    top_state = state_revenue.index[0]

    st.markdown(
        '<div class="insight-box">'
        '<h3>🗺️ Geographic Expansion</h3>'
        f'<p><b>{top_state}</b> generates the highest '
        'revenue among states. Similar customer acquisition '
        'strategies can be tested in other high-potential '
        'states to expand regional revenue.</p>'
        '</div>',
        unsafe_allow_html=True
    )

    payment_counts = (
        payment_data[
            "payment_type"
        ]
        .value_counts()
    )

    most_used_payment = (
        payment_counts.index[0]
    )

    st.markdown(
        '<div class="insight-box">'
        '<h3>💳 Payment Optimization</h3>'
        f'<p><b>{most_used_payment}</b> is the most frequently '
        'used payment method. The company should ensure a '
        'smooth checkout experience for this method while '
        'encouraging alternative payment options where useful.</p>'
        '</div>',
        unsafe_allow_html=True
    )


    if "seller_id" in master.columns:

        seller_revenue = (
            master
            .groupby(
                "seller_id"
            )["payment_value"]
            .sum()
            .sort_values(
                ascending=False
            )
        )

        st.markdown(
            '<div class="insight-box">'
            '<h3>🏪 Seller Management</h3>'
            f'<p>The highest-revenue seller generated '
            f'<b>R$ {seller_revenue.iloc[0]:,.2f}</b>. '
            'Top-performing sellers can be studied to '
            'identify successful pricing, product and '
            'fulfillment practices.</p>'
            '</div>',
            unsafe_allow_html=True
        )


    st.markdown(
        '<div class="insight-box">'
        '<h3>🚚 Delivery Improvement</h3>'
        '<p>Delivery performance should be monitored '
        'continuously because delays can negatively affect '
        'customer satisfaction and repeat purchases. '
        'High-delay regions and sellers should receive '
        'special attention.</p>'
        '</div>',
        unsafe_allow_html=True
    )

 

    st.markdown("---")

    st.success(
        "Overall Recommendation: "
        "Prioritize customer retention, strengthen "
        "high-performing regions and sellers, optimize "
        "checkout/payment experience, and reduce delivery "
        "delays to improve long-term revenue growth."
    )
