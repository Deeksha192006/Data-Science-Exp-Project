import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
import numpy as np

# Set page configuration
st.set_page_config(page_title="Rice Yield Prediction", layout="wide", page_icon="🌾")

# Load the trained model
@st.cache_resource
def load_model():
    return joblib.load("model.pkl")

# Load dataset for visualization purposes
@st.cache_data
def load_data():
    return pd.read_csv("Rice_Prediction/rice_prediction_output.csv")

try:
    model = load_model()
    df = load_data()
except Exception as e:
    st.error("Error loading model or data. Have you run the training script yet?")
    st.stop()

# --- HEADER ---
st.title("🌾 AgriTech: Rice Yield Optimizer & Dashboard")
st.markdown("Use this AI-powered dashboard to forecast your harvest, optimize your inputs in real-time, and discover high-yield strategies from historical data.")

# --- SIDEBAR INPUTS ---
st.sidebar.header("🚜 Farm Parameters")

with st.sidebar.expander("🌾 Crop Parameters", expanded=True):
    paddy_input_kg = st.number_input("Paddy Input (kg)", min_value=0.0, value=1000.0)
    variety = st.selectbox("Variety Code", options=sorted(df['variety'].unique()))
    seedrate_kg = st.number_input("Seedrate (kg)", min_value=0.0, value=80.0)
    crop_duration = st.number_input("Crop Duration (days)", min_value=90, max_value=180, value=120)

with st.sidebar.expander("🌤️ Weather Parameters", expanded=False):
    min_temp = st.slider("Min Temp (1-30 days) °C", min_value=10.0, max_value=30.0, value=20.0)
    max_temp = st.slider("Max Temp (1-30 days) °C", min_value=25.0, max_value=45.0, value=35.0)
    humidity = st.slider("Relative Humidity (%)", min_value=40.0, max_value=100.0, value=75.0)

with st.sidebar.expander("💧 Post-Harvest & Processing", expanded=False):
    irrigation_type = st.selectbox("Irrigation Type", sorted(df['irrigation_type'].unique()))
    harvest_method = st.selectbox("Harvest Method", sorted(df['harvest_method'].unique()))
    moisture = st.slider("Moisture at Milling (%)", min_value=10.0, max_value=25.0, value=14.0)
    broken_rice = st.number_input("Broken Rice (%)", min_value=0.0, max_value=20.0, value=5.0)
    milling_recovery = st.number_input("Milling Recovery (%)", min_value=40.0, max_value=80.0, value=65.0)

# Build Input Data structure
input_data = pd.DataFrame([[paddy_input_kg, variety, seedrate_kg, min_temp, max_temp, 
                            humidity, moisture, irrigation_type, harvest_method, 
                            crop_duration, broken_rice, milling_recovery]],
                          columns=['paddy_input_kg', 'variety', 'seedrate_kg', 'min_temp_d1_d30_c', 
                                   'max_temp_d1_d30_c', 'relative_humidity_d1_d30_pct', 
                                   'moisture_at_milling_pct', 'irrigation_type', 'harvest_method', 
                                   'crop_duration_days', 'broken_rice_pct', 'milling_recovery_pct'])

# REAL TIME PREDICTION
prediction = model.predict(input_data)[0]
average_yield = df['rice_output_kg'].mean()
peak_yield = df['rice_output_kg'].max()
delta = prediction - average_yield

# --- TOP MAIN SCREEN: KPIs & PREDICTION ---
st.markdown("### 🎯 Live Farm Prediction Profile")
st.markdown("Your predicted yield recalculates instantly as you adjust any slider on the left.")

kpi1, kpi2, kpi3 = st.columns(3)

with kpi1:
    st.metric(label="Predicted Rice Output (kg)", value=f"{prediction:,.2f} kg", delta=f"{delta:,.2f} kg vs Avg", delta_color="normal")
with kpi2:
    st.metric(label="Milling Efficiency", value=f"{milling_recovery}%", delta="Post-Harvest Setup", delta_color="off")
with kpi3:
    st.metric(label="Compared to Maximum Yield", value=f"{(prediction/peak_yield)*100:,.1f}%", delta="Of Absolute Potential", delta_color="off")

st.markdown("---")

# --- MAIN DASHBOARD TABS ---
tab1, tab2, tab3, tab4 = st.tabs(["💡 AI Yield Optimizer", "📊 Advanced Analytics Explorer", "🧠 Explainable AI", "📋 Raw Data"])

with tab1:
    st.subheader("What-If Simulation: Optimize Your Actions")
    st.markdown("Select a variable you can control below to see how increasing or decreasing it changes your total yield (while keeping all other inputs constant).")
    
    sim_var = st.selectbox("Select Parameter to Optimize", 
                            ['seedrate_kg', 'paddy_input_kg', 'milling_recovery_pct', 'crop_duration_days'])
    
    # Generate simulated curve
    sim_steps = 40
    base_val = input_data[sim_var].iloc[0]
    min_val = df[sim_var].min()
    max_val = df[sim_var].max()
    test_range = np.linspace(min_val, max_val, sim_steps)
    
    # Simulate by copying row
    simulated_df = pd.concat([input_data]*sim_steps, ignore_index=True)
    simulated_df[sim_var] = test_range
    sim_predictions = model.predict(simulated_df)
    
    line_df = pd.DataFrame({sim_var: test_range, 'Predicted Output (kg)': sim_predictions})
    fig_sim = px.line(line_df, x=sim_var, y='Predicted Output (kg)', 
                      markers=True, title=f"Yield vs {sim_var}")
    fig_sim.add_vline(x=base_val, line_dash="dash", line_color="orange", annotation_text="Your Current Setup")
    fig_sim.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig_sim, use_container_width=True)

with tab2:
    st.subheader("Historical Farm Analytics")
    
    st.markdown("**Parallel Coordinates Plot: Analyzing The Optimal Path**")
    st.caption("Follow the colored lines to see what combinations of temperature, inputs, and milling create the highest yields (darkest lines).")
    # Sample to prevent browser lag while keeping pattern clarity
    pc_data = df.sample(min(800, len(df)))
    fig_pc = px.parallel_coordinates(pc_data, color="rice_output_kg", 
                                     labels={"rice_output_kg": "Output (kg)",
                                             "paddy_input_kg": "Paddy Input",
                                             "relative_humidity_d1_d30_pct": "Humid%", 
                                             "milling_recovery_pct": "Mill Recov%", 
                                             "seedrate_kg": "SeedRate"},
                                     color_continuous_scale=px.colors.diverging.Tealrose,
                                     color_continuous_midpoint=pc_data['rice_output_kg'].mean())
    fig_pc.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)", margin=dict(l=40, r=40, b=40, t=40))
    st.plotly_chart(fig_pc, use_container_width=True)
    
    st.markdown("---")
    
    r1_col1, r1_col2 = st.columns(2)
    with r1_col1:
        st.markdown("**Feature Correlation Heatmap**")
        cols = [c for c in df.columns if c != 'Predicted_Output']
        corr = df[cols].corr(numeric_only=True).round(2)
        fig_heat = px.imshow(corr, text_auto=True, color_continuous_scale='RdBu_r', aspect="auto")
        fig_heat.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig_heat, use_container_width=True)
        
    with r1_col2:
        st.markdown("**Yield by Irrigation & Harvest Type**")
        fig_box = px.box(df, x='irrigation_type', y='rice_output_kg', color='harvest_method')
        fig_box.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig_box, use_container_width=True)

with tab3:
    st.subheader("Machine Learning Insights")
    st.markdown("Our Random Forest model doesn't just predict; it learns. Here is precisely how much weight it gave to each parameter:")
    importance = model.feature_importances_
    features = input_data.columns
    imp_df = pd.DataFrame({'Feature': features, 'Importance': importance}).sort_values('Importance', ascending=False)
    
    fig_imp = px.bar(imp_df, x='Importance', y='Feature', orientation='h', color='Importance', color_continuous_scale='Viridis')
    fig_imp.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig_imp, use_container_width=True)

with tab4:
    st.subheader("Data Inspector")
    st.dataframe(df.head(1000), use_container_width=True)
