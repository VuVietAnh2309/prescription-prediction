import streamlit as st
from modules.chatbot import chatbot_response
from modules.visualization import visualize_data

st.set_page_config(page_title="Chatbot Tư Vấn Đơn Thuốc", page_icon="💊")
st.markdown("<h1 style='text-align: center; color: #4CAF50;'>💊 Chatbot Tư Vấn Đơn Thuốc</h1>", unsafe_allow_html=True)

with st.form("chatbot_form"):
    col1, col2 = st.columns(2)
    with col1:
        age_group = st.text_input("👶 Tuổi", placeholder="Ví dụ: 35")
        province_group = st.text_input("📍 Tỉnh thành", placeholder="Ví dụ: Hồ Chí Minh")
    with col2:
        gender_group = st.selectbox("⚤ Giới tính", ["Nam", "Nữ"])
        icdCode_group = st.text_input("🩺 Mã ICD", placeholder="Ví dụ: E11")

    user_input = st.text_area("✍️ Nhập câu hỏi", placeholder="Nhập câu hỏi về đơn thuốc")
    submit_button = st.form_submit_button("📝 Gửi")

if submit_button and user_input:
    response = chatbot_response(user_input, age_group, province_group, gender_group, icdCode_group)
    st.markdown(f"**📝 Đơn thuốc:**\n\n{response}")

# Hiển thị dữ liệu
if st.button("📊 Trực quan hóa dữ liệu"):
    visualize_data()

#Run app 
#streamlit run main.py