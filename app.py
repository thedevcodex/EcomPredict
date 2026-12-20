import streamlit as st
import joblib
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

model = joblib.load('revenue_prediction_model.pkl')
df = pd.read_csv('ecommerce_cleaned.csv')
st.set_page_config(
    page_title='EcomPredict',
    page_icon="🛒",
    layout='wide',
    initial_sidebar_state='expanded'
)
st.markdown("""
<style>
.card{
color:white;
padding:10px;
}
.card-content{
padding:20px;
}
div[data-testid="stFormSubmitButton"] > button {
    background-color: purple;
    color: white;
    border-radius: 8px;
    font-weight: bold;
}

div[data-testid="stFormSubmitButton"] > button:hover {
    background-color: #45a049;
    color: white;
}


</style>


""",unsafe_allow_html=True)
st.markdown("""
<style>
[data-testid="stMetric"] {
    background-color: #E8F1FF;
    border: 1px solid #B8D4FF;
    padding: 20px;
    border-radius: 12px;
}

[data-testid="stMetricLabel"] {
    color: #1E3A8A;
    font-size: 16px;
    font-weight: bold;
}

[data-testid="stMetricValue"] {
    color: #1D4ED8;
    font-size: 28px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

st.title('EcomPredict')

tab1,tab2,tab3 = st.tabs(["Dashboard","Revenue Prediction","About"])

with tab1:
    col1,col2,col3,col4 = st.columns(4)
    col1.metric("Total Orders",df['order_id'].nunique())
    col2.metric("Total Customers",df['customer_id'].nunique())
    col3.metric("Total Revenue",f"₹{df['revenue'].sum():,.2f}")
    col4.metric("Average Order Value",f"₹{df['revenue'].mean():,.2f}")

    monthly_revenue = df.groupby('month')['revenue'].sum()
    st.subheader('Monthly Revenue')
    st.bar_chart(monthly_revenue,color="#EE6313")

    col1,col2 = st.columns(2)
    category_revenue = df.groupby('product_category')['revenue'].sum()
    region_revenue = df.groupby('region')['revenue'].sum().reset_index()

    with col1:
        st.subheader("Product Category Revenue")
        st.area_chart(category_revenue, color="#43EE13")
    with col2:
        st.subheader("Region Wise Revenue")
        fig = px.pie(
            region_revenue,
            names='region',
            values='revenue',
            hole=0.4
        )
        st.plotly_chart(fig,use_container_width=True)

with tab2:
    st.subheader("Fill The Below Details")
    with st.form("Details"):
        col1,col2 = st.columns(2)
        with col1:
            delivery_days = st.number_input("Enter Delivery Days",0)
            customer_rating = st.number_input("Enter Customer Rating")
            order_year = st.selectbox("Select Year",['2021','2022','2023','2024'])
            year_value = order_year

            order_day = st.number_input("Enter day (1 to 31)",1,31)
            dayofweek = st.selectbox("Select Day of Week",['Monday',"Tuesday",'Wednesday','Thursday','Friday','Saturday','Sunday'])
            dayofweek_dict = {
                
                "Monday":0,
                "Tuesday":1,
                "Wednesday":2,
                "Thursday":3,
                "Friday":4,
                "Saturday":5,
                "Sunday": 6
            }
            dayofweek_value= dayofweek_dict[dayofweek]
        with col2:
            product_category = st.selectbox("Select Product Category",["Beauty","Clothing","Electronics","Home"])
            cat_dict = {
                "Beauty":(1,0,0,0),
                "Clothing":(0,1,0,0),
                "Electronics":(0,0,1,0),
                "Home":(0,0,0,1)
            }
            Beauty,Clothing,Electronics,Home = cat_dict[product_category]
            region = st.selectbox("Select Region",["East","North","South","West"])
            region_dict = {
                "East":(1,0,0,0),
                "North":(0,1,0,0),
                "South":(0,0,1,0),
                "West":(0,0,0,1)
            }
            East,North,South,West = region_dict[region]
            payment = st.selectbox("Select Payment Method",["COD","Card","Wallet"])
            payment_dict = {
                "COD":(1,0,0),
                "Card":(0,1,0),
                "Wallet":(0,0,1)
            }
            COD,Card,Wallet = payment_dict[payment]
            month = st.selectbox("Select Month",["April","August","December","February","January","July","June","March","May","November","October","September"])
            month_dict = {
                "April":(1,0,0,0,0,0,0,0,0,0,0,0),
                "August":(0,1,0,0,0,0,0,0,0,0,0,0),
                "December":(0,0,1,0,0,0,0,0,0,0,0,0),
                "February":(0,0,0,1,0,0,0,0,0,0,0,0),
                "January":(0,0,0,0,1,0,0,0,0,0,0,0),
                "July":(0,0,0,0,0,1,0,0,0,0,0,0),
                "June":(0,0,0,0,0,0,1,0,0,0,0,0),
                "March":(0,0,0,0,0,0,0,1,0,0,0,0),
                "May":(0,0,0,0,0,0,0,0,1,0,0,0),
                "November":(0,0,0,0,0,0,0,0,0,1,0,0),
                "October":(0,0,0,0,0,0,0,0,0,0,1,0),
                "September":(0,0,0,0,0,0,0,0,0,0,0,1)
            }
            April,August,December,February,January,July,June,March,May,November,October,September = month_dict[month]
            data = [[
                delivery_days,customer_rating,year_value,order_day,
                dayofweek_value,Beauty,Clothing,Electronics,Home,East,North,South,West,
                COD,Card,Wallet,April,August,December,February,January,July,June,March,May,November,
                October,September
            ]]
            if st.form_submit_button('Predict'):
                if (delivery_days==0 or customer_rating==0):
                    st.warning("⚠️ Please fill in all the required fields.")
                else:
                    pred = model.predict(data)
                    st.success(f"Revenue: ₹{pred.round(2)[0]}")
    st.caption("Built by thedevcodex") 
with tab3:
    st.markdown("""## About EcomPredict

EcomPredict is an end-to-end E-commerce Analytics and Revenue Prediction project that transforms raw e-commerce data into meaningful business insights. It uses Python for data cleaning and exploratory data analysis, MySQL for data querying, and Power BI for interactive dashboard visualization. Machine Learning models are developed to predict revenue, with a Streamlit web application providing an easy-to-use interface for exploring insights and generating predictions.

**Technologies Used:** Python, Pandas, NumPy, Matplotlib, Seaborn, Plotly, MySQL, Power BI, Scikit-learn, XGBoost, and Streamlit.

**Developer:** [GitHub](https://github.com/thedevcodex) | [LinkedIn](https://www.linkedin.com/in/sudhasudalaimani/)
""")