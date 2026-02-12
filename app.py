import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Wireshark Dashboard", layout="wide")

st.title("📡 Wireshark Network Traffic Dashboard")

# Upload CSV
uploaded_file = st.file_uploader("Upload Wireshark CSV File", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("📄 Raw Data Preview")
    st.dataframe(df.head(20))

    # Convert Time column if exists
    if "Time" in df.columns:
        df["Time"] = pd.to_numeric(df["Time"], errors="coerce")

    # Summary Metrics
    total_packets = len(df)
    total_data = df["Length"].sum() if "Length" in df.columns else 0
    unique_sources = df["Source"].nunique() if "Source" in df.columns else 0
    unique_destinations = df["Destination"].nunique() if "Destination" in df.columns else 0

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("📦 Total Packets", total_packets)
    col2.metric("📊 Total Data (Bytes)", total_data)
    col3.metric("🌍 Unique Source IPs", unique_sources)
    col4.metric("🎯 Unique Destination IPs", unique_destinations)

    st.divider()

    # Protocol Analysis
    if "Protocol" in df.columns:
        st.subheader("📌 Protocol Distribution")

        protocol_count = df["Protocol"].value_counts().reset_index()
        protocol_count.columns = ["Protocol", "Count"]

        fig_protocol = px.pie(protocol_count, names="Protocol", values="Count",
                              title="Protocol Usage")
        st.plotly_chart(fig_protocol, use_container_width=True)

    st.divider()

    # Top Source IPs
    if "Source" in df.columns:
        st.subheader("🔥 Top Source IPs")

        top_sources = df["Source"].value_counts().head(10).reset_index()
        top_sources.columns = ["Source", "Packets"]

        fig_sources = px.bar(top_sources, x="Source", y="Packets",
                             title="Top 10 Source IPs")
        st.plotly_chart(fig_sources, use_container_width=True)

    st.divider()

    # Top Destination IPs
    if "Destination" in df.columns:
        st.subheader("🎯 Top Destination IPs")

        top_dest = df["Destination"].value_counts().head(10).reset_index()
        top_dest.columns = ["Destination", "Packets"]

        fig_dest = px.bar(top_dest, x="Destination", y="Packets",
                          title="Top 10 Destination IPs")
        st.plotly_chart(fig_dest, use_container_width=True)

    st.divider()

    # Packet Length Distribution
    if "Length" in df.columns:
        st.subheader("📏 Packet Length Distribution")

        fig_length = px.histogram(df, x="Length", nbins=30,
                                  title="Packet Size Histogram")
        st.plotly_chart(fig_length, use_container_width=True)

    st.divider()

    # Traffic over time
    if "Time" in df.columns:
        st.subheader("⏱ Packets Over Time")

        df_time = df.groupby(df["Time"].astype(int)).size().reset_index(name="Packets")
        df_time.columns = ["Time", "Packets"]

        fig_time = px.line(df_time, x="Time", y="Packets",
                           title="Packets per Second")
        st.plotly_chart(fig_time, use_container_width=True)

else:
    st.info("👆 Upload your Wireshark CSV file to start analysis.")
