
import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
from pathlib import Path

from pulsar_simulation import generate_pulsar_signal
from signal_processing import process_pulsar_signal
from navigation import estimate_navigation
from position_estimation import estimate_spacecraft_position


# =========================================
# PROJECT PATH
# =========================================

BASE_DIR = Path(__file__).resolve().parent


# =========================================
# PAGE CONFIGURATION
# =========================================

st.set_page_config(
    page_title="XNAV | Space Navigation",
    page_icon="🌌",
    layout="wide"
)


# =========================================
# CUSTOM CSS
# =========================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #050816, #101b35);
    color: white;
}

h1, h2, h3 {
    color: #5ee7ff;
}

div[data-testid="stMetric"] {
    background: rgba(20, 40, 75, 0.65);
    border: 1px solid #245477;
    padding: 15px;
    border-radius: 12px;
}

.stButton > button {
    background: linear-gradient(90deg, #087ea4, #00c6ff);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)


# =========================================
# HEADER
# =========================================

st.title("🌌 XNAV SPACE NAVIGATION SYSTEM")

st.markdown(
    "### Pulsar Signal Analysis | Adaptive Filtering | 3D Position Estimation"
)

st.markdown("---")


# =========================================
# SIDEBAR
# =========================================

st.sidebar.title("🚀 Mission Control")

samples = st.sidebar.slider(
    "Signal Samples",
    500, 2000, 1000, 100
)

period = st.sidebar.slider(
    "Pulsar Period",
    50, 200, 100
)

noise_level = st.sidebar.slider(
    "Noise Level",
    0.05, 0.50, 0.15, 0.05
)

st.sidebar.markdown("---")

st.sidebar.info(
    "XNAV Educational Simulation\n\n"
    "Pulsar signal analysis and synthetic position estimation."
)


# =========================================
# RUN SIMULATION
# =========================================

if st.button("🚀 RUN XNAV SIMULATION"):

    with st.spinner("Running XNAV mission simulation..."):

        # Signal generation
        pulsar_data = generate_pulsar_signal(
            samples=samples,
            period=period,
            noise_level=noise_level
        )

        # Signal processing
        processed_data = process_pulsar_signal(
            pulsar_data
        )

        # Save signal files inside project folder
        pulsar_data.to_csv(
            BASE_DIR / "pulsar_signal.csv",
            index=False
        )

        processed_data.to_csv(
            BASE_DIR / "processed_pulsar_signal.csv",
            index=False
        )

        # Navigation analysis
        navigation_result = estimate_navigation(
            processed_data,
            period=period
        )

        # Position estimation
        position_result = estimate_spacecraft_position()

    st.success("XNAV Simulation Completed Successfully!")

    st.session_state["pulsar_data"] = pulsar_data
    st.session_state["processed_data"] = processed_data
    st.session_state["navigation_result"] = navigation_result
    st.session_state["position_result"] = position_result


# =========================================
# DISPLAY SIMULATION RESULTS
# =========================================

if "pulsar_data" in st.session_state:

    pulsar_data = st.session_state["pulsar_data"]
    processed_data = st.session_state["processed_data"]
    navigation_result = st.session_state["navigation_result"]
    position_result = st.session_state["position_result"]


    # =====================================
    # NAVIGATION OVERVIEW
    # =====================================

    st.header("📡 Navigation Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Samples",
        navigation_result["Samples"]
    )

    col2.metric(
        "Correlation Score",
        f'{navigation_result["Correlation_Score"]:.4f}'
    )

    col3.metric(
        "Navigation Status",
        navigation_result["Navigation_Status"]
    )

    st.markdown("---")


    # =====================================
    # PULSAR SIGNAL ANALYSIS
    # =====================================

    st.header("📊 Pulsar Signal Analysis")

    fig_signal = go.Figure()

    fig_signal.add_trace(
        go.Scatter(
            x=pulsar_data["Time"],
            y=pulsar_data["Noisy_Signal"],
            mode="lines",
            name="Noisy Signal"
        )
    )

    fig_signal.add_trace(
        go.Scatter(
            x=processed_data["Time"],
            y=processed_data["Filtered_Signal"],
            mode="lines",
            name="Filtered Signal"
        )
    )

    fig_signal.update_layout(
        title="Noisy vs Filtered Pulsar Signal",
        xaxis_title="Time Samples",
        yaxis_title="Signal Amplitude",
        template="plotly_dark",
        height=450
    )

    st.plotly_chart(
        fig_signal,
        use_container_width=True
    )


    # =====================================
    # ORIGINAL VS FILTERED SIGNAL
    # =====================================

    st.subheader("Original vs Filtered Signal")

    fig_compare = go.Figure()

    fig_compare.add_trace(
        go.Scatter(
            x=processed_data["Time"],
            y=processed_data["Original_Signal"],
            mode="lines",
            name="Original Signal"
        )
    )

    fig_compare.add_trace(
        go.Scatter(
            x=processed_data["Time"],
            y=processed_data["Filtered_Signal"],
            mode="lines",
            name="Filtered Signal"
        )
    )

    fig_compare.update_layout(
        template="plotly_dark",
        xaxis_title="Time",
        yaxis_title="Amplitude",
        height=400
    )

    st.plotly_chart(
        fig_compare,
        use_container_width=True
    )


    # =====================================
    # 3D POSITION ESTIMATION
    # =====================================

    st.markdown("---")

    st.header("🛰️ 3D Spacecraft Position Estimation")

    true_position = position_result["True_Position_km"]
    estimated_position = position_result["Estimated_Position_km"]

    pcol1, pcol2, pcol3 = st.columns(3)

    pcol1.metric(
        "Position Error",
        f'{position_result["Position_Error_km"]:.6f} km'
    )

    pcol2.metric(
        "Clock Bias",
        f'{position_result["Clock_Bias_seconds"]:.8f} s'
    )

    pcol3.metric(
        "Position Dimensions",
        "3D (X, Y, Z)"
    )

    fig_3d = go.Figure()

    fig_3d.add_trace(
        go.Scatter3d(
            x=[true_position[0]],
            y=[true_position[1]],
            z=[true_position[2]],
            mode="markers",
            name="True Position",
            marker=dict(size=9, color="#00ff99")
        )
    )

    fig_3d.add_trace(
        go.Scatter3d(
            x=[estimated_position[0]],
            y=[estimated_position[1]],
            z=[estimated_position[2]],
            mode="markers",
            name="Estimated Position",
            marker=dict(size=9, color="#ff4dff")
        )
    )

    fig_3d.add_trace(
        go.Scatter3d(
            x=[true_position[0], estimated_position[0]],
            y=[true_position[1], estimated_position[1]],
            z=[true_position[2], estimated_position[2]],
            mode="lines",
            name="Position Difference",
            line=dict(color="white", width=4, dash="dash")
        )
    )

    fig_3d.update_layout(
        title="3D Spacecraft Position Visualization",
        scene=dict(
            xaxis_title="X Position (km)",
            yaxis_title="Y Position (km)",
            zaxis_title="Z Position (km)",
            bgcolor="#071326"
        ),
        template="plotly_dark",
        height=600
    )

    st.plotly_chart(
        fig_3d,
        use_container_width=True
    )

    position_table = pd.DataFrame({
        "Coordinate": ["X (km)", "Y (km)", "Z (km)"],
        "True Position": true_position,
        "Estimated Position": estimated_position
    })

    st.subheader("📍 Position Coordinates")

    st.dataframe(
        position_table,
        use_container_width=True,
        hide_index=True
    )


# =========================================
# EVALUATION RESULTS
# =========================================

st.markdown("---")

st.header("📈 XNAV Evaluation Performance")

evaluation_file = BASE_DIR / "evaluation_results.csv"

if evaluation_file.exists():

    evaluation_data = pd.read_csv(evaluation_file)

    st.dataframe(
        evaluation_data,
        use_container_width=True,
        hide_index=True
    )

    # Noise vs Correlation
    if "Correlation_Score" in evaluation_data.columns:

        fig_evaluation = go.Figure()

        fig_evaluation.add_trace(
            go.Scatter(
                x=evaluation_data["Noise_Level"],
                y=evaluation_data["Correlation_Score"],
                mode="lines+markers",
                name="Correlation Score",
                line=dict(width=3)
            )
        )

        fig_evaluation.update_layout(
            title="Noise Level vs Correlation Score",
            xaxis_title="Noise Level",
            yaxis_title="Correlation Score",
            template="plotly_dark",
            height=400
        )

        st.plotly_chart(
            fig_evaluation,
            use_container_width=True
        )

    # Evaluation status chart
    if "Navigation_Status" in evaluation_data.columns:

        status_counts = (
            evaluation_data["Navigation_Status"]
            .value_counts()
            .reset_index()
        )

        status_counts.columns = [
            "Navigation Status",
            "Number of Tests"
        ]

        fig_status = go.Figure(
            data=[
                go.Bar(
                    x=status_counts["Navigation Status"],
                    y=status_counts["Number of Tests"],
                    name="Test Results"
                )
            ]
        )

        fig_status.update_layout(
            title="Navigation Status Distribution",
            xaxis_title="Navigation Status",
            yaxis_title="Number of Tests",
            template="plotly_dark",
            height=350
        )

        st.plotly_chart(
            fig_status,
            use_container_width=True
        )

else:

    st.warning(
        "Evaluation results not found. Run evaluation.py first."
    )


# =========================================
# ADAPTIVE FILTERING RESULTS
# =========================================

st.markdown("---")

st.header("⚙️ Adaptive Filtering Performance")

adaptive_file = BASE_DIR / "adaptive_results.csv"

if adaptive_file.exists():

    adaptive_data = pd.read_csv(adaptive_file)

    st.dataframe(
        adaptive_data,
        use_container_width=True,
        hide_index=True
    )

    # Noise vs RMSE
    fig_rmse = go.Figure()

    fig_rmse.add_trace(
        go.Scatter(
            x=adaptive_data["Noise_Level"],
            y=adaptive_data["RMSE"],
            mode="lines+markers",
            name="RMSE",
            line=dict(width=3)
        )
    )

    fig_rmse.update_layout(
        title="Noise Level vs Adaptive Filtering RMSE",
        xaxis_title="Noise Level",
        yaxis_title="RMSE",
        template="plotly_dark",
        height=400
    )

    st.plotly_chart(
        fig_rmse,
        use_container_width=True
    )

    # Adaptive window size comparison
    fig_window = go.Figure()

    fig_window.add_trace(
        go.Bar(
            x=adaptive_data["Noise_Level"],
            y=adaptive_data["Adaptive_Window_Size"],
            name="Window Size"
        )
    )

    fig_window.update_layout(
        title="Adaptive Window Size Selection",
        xaxis_title="Noise Level",
        yaxis_title="Window Size",
        template="plotly_dark",
        height=400
    )

    st.plotly_chart(
        fig_window,
        use_container_width=True
    )

else:

    st.warning(
        "Adaptive results not found. Run adaptive.py first."
    )


# =========================================
# DOWNLOAD SECTION
# =========================================

st.markdown("---")

st.header("📥 Download XNAV Results")

if "processed_data" in st.session_state:

    csv_signal = st.session_state[
        "processed_data"
    ].to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Processed Signal",
        data=csv_signal,
        file_name="xnav_processed_signal.csv",
        mime="text/csv"
    )

if evaluation_file.exists():

    st.download_button(
        "Download Evaluation Results",
        data=evaluation_file.read_bytes(),
        file_name="evaluation_results.csv",
        mime="text/csv"
    )

if adaptive_file.exists():

    st.download_button(
        "Download Adaptive Results",
        data=adaptive_file.read_bytes(),
        file_name="adaptive_results.csv",
        mime="text/csv"
    )


# =========================================
# INITIAL SCREEN
# =========================================

if "pulsar_data" not in st.session_state:

    st.info(
        "Welcome to XNAV Mission Control. "
        "Adjust mission parameters and click RUN XNAV SIMULATION."
    )


# =========================================
# FOOTER
# =========================================

st.markdown("---")

st.caption(
    "XNAV | Educational Space Navigation Simulation | "
    "Synthetic data demonstration, not an operational spacecraft navigation system."
)
