import streamlit as st
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex, Document
from modules.config import openai_config
from llama_index.core.prompts import Prompt
from llama_index.core.node_parser import TokenTextSplitter

text_splitter = TokenTextSplitter(chunk_size=300, chunk_overlap=50)  # Chia mỗi đoạn ~300 token, chồng lấn 50 token


# Load dữ liệu vào session_state
if "index_age_group0" not in st.session_state:
    try:
        data_age_group0 = SimpleDirectoryReader('./Data/Data_format').load_data()
        
        # Thử nghiệm cắt các đoạn trước khi đưa vào embeddings
        # Áp dụng chunking
        chunked_documents = []
        for doc in data_age_group0:
            chunks = text_splitter.split_text(doc.text)
            for chunk in chunks:
                chunked_documents.append(Document(text=chunk))  # Chuyển thành Document

        # Kiểm tra nếu có dữ liệu
        if chunked_documents:
            st.session_state.index_age_group0 = VectorStoreIndex.from_documents(
                chunked_documents, language="vi", embed_model=openai_config["embed_model"]
            )
        else:
            raise ValueError("Không có dữ liệu sau khi chunking!")

        # Tự động ngắt dữ liệu theo cách ngắt mặc dịnh của VectorStoreIndex
        # st.session_state.index_age_group0 = VectorStoreIndex.from_documents(
        #     data_age_group0, language="vi", embed_model=openai_config["embed_model"]
        # )
    except Exception as e:
        print(f"Lỗi khi tải dữ liệu: {e}")
        st.session_state.index_age_group0 = None

# Thiết lập query engine
query_engine = st.session_state.index_age_group0.as_query_engine(
    llm=openai_config["llm_model"],
    similarity_top_k=2, #Chọn k cho phù hợp với ngữ cảnh thường thì từ 1-5, cái này sẽ kiểm nghiệm thêm 
    language="vi",
    retrieval_model="hybrid",
)

# Template Prompt
template_prompt = """
Thông tin bệnh nhân:
- **Giới tính**: {gender_group}
- **Tuổi**: {age_group}
- **Tỉnh thành**: {province_group}
- **Mã bệnh**: {icdCode_group}

**Nhiệm vụ**:
{question}

**Yêu cầu quan trọng**:
1. Đưa ra danh sách thuốc gồm các loại thuốc xuất hiện nhiều nhất với thông tin người bệnh trên.
2. Liệt kê các thuốc phổ biến và cần thiết từ dữ liệu đã được tôi cung cấp cho bạn.
"""

# Thử thay đổi template
# Thay đổi yêu cầu đầu vào bằng việc chuyển hẳn sang đầu vào và đầu ra là đơn thuốc


def chatbot_response(user_input, age_group, province_group, gender_group, icdCode_group):
    prompt_filled = template_prompt.format(
        age_group=age_group, province_group=province_group,
        gender_group=gender_group, icdCode_group=icdCode_group, question=user_input
    )
    
    try:
        # Lấy tài liệu được truy xuất trước khi gửi vào LLM (check)
        retrieved_docs = query_engine.retriever.retrieve(prompt_filled)
        
        # Thử in nội dung context (check)
        print("\n🔍 **Các tài liệu được truy xuất:**")
        for i, doc in enumerate(retrieved_docs):
            print(f"📌 **Document {i+1}:**\n{doc.text[:500]}...\n") 

        response = query_engine.query(prompt_filled)
    except Exception as e:
        response = "Xin lỗi, hệ thống đang gặp lỗi!"
        print(f"Lỗi: {e}")

    return response
