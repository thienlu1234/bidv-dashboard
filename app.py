import streamlit as st
import pandas as pd

st.set_page_config(page_title="BIDV Dashboard", layout="wide")

st.title("📊 BIDV Customer Dashboard")
st.write("Upload file Excel để bắt đầu")

uploaded_file = st.file_uploader(
    "Chọn file Excel hoặc CSV",
    type=["xlsb", "xlsx", "csv"]
)

def load_data(file):
    name = file.name.lower()

    if name.endswith(".csv"):
        return pd.read_csv(file)

    if name.endswith(".xlsx"):
        return pd.read_excel(file)

    if name.endswith(".xlsb"):
        return pd.read_excel(file, engine="pyxlsb")

    return None

if uploaded_file:
    try:
        df = load_data(uploaded_file)

        st.success("Đọc file thành công")

        st.write("### Kích thước dữ liệu")
        st.write(f"Số dòng: {df.shape[0]}")
        st.write(f"Số cột: {df.shape[1]}")

        st.write("### Danh sách cột")
        st.write(df.columns.tolist())

        st.write("### Preview dữ liệu")
        st.dataframe(df.head(20), use_container_width=True)

    except Exception as e:
        st.error(f"Lỗi: {e}")