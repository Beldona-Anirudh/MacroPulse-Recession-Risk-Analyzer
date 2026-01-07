import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

@st.cache_data
def load_data():
    np.random.seed(42)
    years = np.arange(2000, 2025)
    data = pd.DataFrame({
        "Year": years,
        "GDP Growth (%)": np.random.normal(2, 1.5, len(years)),
        "Unemployement Rate (%)": np.random.normal(6, 1.2, len(years)),
        "Inflation Rate (%)": np.random.normal(2.5, 1.0, len(years)),
        "Interest Rate (%)": np.random.normal(3, 1.0, len(years)),
        "Industrial Production Index": np.random.normal(3, 1.0, len(years)),
    })
    return data  # simulated economic dataset [file:1]

data = load_data()

st.set_page_config(page_title="Economic Data App", layout="wide")
page = st.sidebar.radio(
    "Navigate",
    ("Title", "Data Overview", "Visualizations 1", "Visualizations 2", "Year Lookup & Output")
)

# Page 1: Title
if page == "Title":
    if page == "Title":
        st.title("Recession Prediction Using Simulated Macroeconomic Indicators (2000–2024)")

        st.subheader("Project Overview")
        st.write(
            "This project presents a comprehensive analysis of key economic indicators to identify "
            "and predict recessionary periods between 2000 and 2024. "
            "The system generates a simulated dataset that reflects realistic macroeconomic trends "
            "and includes the following core variables:"
        )
        st.markdown(
            """
            1. **GDP Growth Rate**  
            2. **Unemployment Rate**  
            3. **Inflation Rate**  
            4. **Interest Rate**  
            5. **Industrial Production Index**
            """
        )

        st.subheader("Exploratory Data Analysis")
        st.write(
            "Using this dataset, the project performs in-depth Exploratory Data Analysis (EDA) to "
            "examine long-term patterns, year-to-year fluctuations, and inter-variable relationships. "
            "Visual tools such as line charts, correlation heatmaps, and distribution plots provide clear "
            "insights into how economic conditions evolve during both stable and recession-prone periods."
        )
    
        st.subheader("Recession Detection Objective")
        st.write(
            "The central objective of the study is to determine whether a recession has occurred in a "
            "given year by evaluating shifts in economic indicators. By combining statistical analysis "
            "with visualization-driven insights, the project highlights how macroeconomic signals can "
            "be leveraged to understand and anticipate economic downturns."
        )
    
        st.subheader("Future Scope")
        st.write(
            "This first stage forms the foundation for more advanced recession-forecasting models and "
            "supports decision-making in financial planning, policy analysis, and economic research."
        )


# Page 2: Data Overview
elif page == "Data Overview":
    st.title("Data Overview")

    st.subheader("Head of the DataFrame")
    st.dataframe(data.head())

    st.subheader("Tail of the DataFrame")
    st.dataframe(data.tail())

    st.subheader("Shape and Columns")
    st.write(f"Rows: **{data.shape[0]}**, Columns: **{data.shape[1]}**")
    st.write(list(data.columns))

    st.subheader("Info (basic types)")
    info_df = pd.DataFrame({
        "column": data.columns,
        "dtype": data.dtypes.astype(str),
        "non_null_count": data.notnull().sum().values
    })
    st.dataframe(info_df)

    st.subheader("Statistical Description")
    st.dataframe(data.describe())

# Page 3: Visualizations 1
elif page == "Visualizations 1":
    st.title("Time Series Visualizations")

    st.subheader("GDP Growth over Years")
    fig1, ax1 = plt.subplots(figsize=(5, 3))
    ax1.plot(data["Year"], data["GDP Growth (%)"], marker="o")
    ax1.set_xlabel("Year")
    ax1.set_ylabel("GDP Growth (%)")
    ax1.grid(True, alpha=0.3)
    st.pyplot(fig1, use_container_width=False)

    st.subheader("Unemployment Rate over Years")
    fig2, ax2 = plt.subplots(figsize=(5, 3))
    ax2.plot(data["Year"], data["Unemployement Rate (%)"], color="orange", marker="o")
    ax2.set_xlabel("Year")
    ax2.set_ylabel("Unemployment Rate (%)")
    ax2.grid(True, alpha=0.3)
    st.pyplot(fig2, use_container_width=False)

# Page 4: Visualizations 2
elif page == "Visualizations 2":
    st.title("Distribution & Relationship Plots")

    st.subheader("Distribution of Inflation Rate")
    fig3, ax3 = plt.subplots(figsize=(5, 3))
    ax3.hist(data["Inflation Rate (%)"], bins=10, color="green", alpha=0.7)
    ax3.set_xlabel("Inflation Rate (%)")
    ax3.set_ylabel("Frequency")
    st.pyplot(fig3, use_container_width=False)

    st.subheader("Interest Rate vs GDP Growth")
    fig4, ax4 = plt.subplots(figsize=(5, 3))
    ax4.scatter(data["Interest Rate (%)"], data["GDP Growth (%)"], color="red", alpha=0.7)
    ax4.set_xlabel("Interest Rate (%)")
    ax4.set_ylabel("GDP Growth (%)")
    st.pyplot(fig4, use_container_width=False)

    st.subheader("Industrial Production vs GDP Growth")
    fig5, ax5 = plt.subplots(figsize=(5, 3))
    ax5.scatter(
        data["Industrial Production Index"],
        data["GDP Growth (%)"],
        color="purple",
        alpha=0.7
    )
    ax5.set_xlabel("Industrial Production Index")
    ax5.set_ylabel("GDP Growth (%)")
    st.pyplot(fig5, use_container_width=False)

# Page 5: Year Lookup & Output (dynamic + recession check)
elif page == "Year Lookup & Output":
    st.title("Year-wise Output (Dynamic)")

    st.write(
        "Enter a year between 2000 and 2024 to see the simulated economic "
        "indicators and a simple rule-based recession message." 
    )

    min_year = int(data["Year"].min())
    max_year = int(data["Year"].max())

    year_input = st.number_input(
        "Select Year",
        min_value=min_year,
        max_value=max_year,
        value=min_year,
        step=1
    )

    # Simple rule-based recession function
    # You can tune these thresholds as you like.
    def check_recession(row):
        gdp = row["GDP Growth (%)"]
        unemp = row["Unemployement Rate (%)"]
        infl = row["Inflation Rate (%)"]
        # Example rule: low/negative growth and high unemployment or high inflation
        if (gdp < 1 and unemp > 7) or (gdp < 0) or (infl > 6):
            return "Recession likely in this year based on the indicators."
        else:
            return "No recession indicated by these indicators for this year."

    if st.button("Show Output for Year"):
        row = data[data["Year"] == year_input]

        if row.empty:
            st.error("No data available for the selected year.")
        else:
            st.subheader(f"Indicators for Year {year_input}")
            st.dataframe(row.reset_index(drop=True))

            r = row.iloc[0]
            col1, col2, col3 = st.columns(3)
            col1.metric("GDP Growth (%)", f"{r['GDP Growth (%)']:.2f}")
            col2.metric("Unemployment Rate (%)", f"{r['Unemployement Rate (%)']:.2f}")
            col3.metric("Inflation Rate (%)", f"{r['Inflation Rate (%)']:.2f}")
            col1, col2 = st.columns(2)
            col1.metric("Interest Rate (%)", f"{r['Interest Rate (%)']:.2f}")
            col2.metric("Industrial Production Index", f"{r['Industrial Production Index']:.2f}")

            # Recession message
            message = check_recession(r)
            if "Recession likely" in message:
                st.error(message)
            else:
                st.success(message)
