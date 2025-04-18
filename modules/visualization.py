import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd


#Xây dựng hàm trực quan hóa dữ liệu để có thể phân tích tần suất xuất hiện các loại thuốc để kiểm nghiệm kết quả đầu ra
def visualize_data():
    try:
        df_visualize = pd.read_excel("./Data/Data_Visualization/data_visualize.xlsx")

        # Top 20 mã ICD phổ biến
        top_20_icd = df_visualize["MAICD"].value_counts().nlargest(20)

        # Top 20 thuốc phổ biến
        top_20_drugs = df_visualize["TENBIETDUOC"].value_counts().nlargest(20)

        st.title("📊 Trực quan hóa dữ liệu")

        # Biểu đồ Mã ICD
        fig1, ax1 = plt.subplots(figsize=(10, 5))
        sns.barplot(x=top_20_icd.values, y=top_20_icd.index, hue=top_20_icd.index, palette="viridis", legend=False, ax=ax1)
        ax1.set_title("Top 20 Mã ICD phổ biến nhất")
        st.pyplot(fig1)  

        # Biểu đồ Thuốc phổ biến
        fig2, ax2 = plt.subplots(figsize=(10, 5))
        sns.barplot(x=top_20_drugs.values, y=top_20_drugs.index, hue=top_20_drugs.index, palette="magma", legend=False, ax=ax2)
        ax2.set_title("Top 20 Thuốc phổ biến nhất")
        st.pyplot(fig2)  

    except Exception as e:
        st.error(f"Lỗi khi tải dữ liệu: {e}")
