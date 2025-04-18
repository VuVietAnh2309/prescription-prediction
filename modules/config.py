import os
from dotenv import load_dotenv
from llama_index.embeddings.openai import OpenAIEmbedding
from llama_index.llms.openai import OpenAI

# Load biến môi trường
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("API key không được tìm thấy! Hãy kiểm tra file .env")

# Cấu hình OpenAI API
openai_config = {
    "api_key": api_key,

    #Sử dụng hai mô hình là text-embedding-3-large hoăc text-embedding-ada-002
    "embed_model": OpenAIEmbedding(model="text-embedding-3-large"), 
    # "embed_model": OpenAIEmbedding(model="text-embedding-ada-002"), 
    
    #Model truy vấn
    "llm_model": OpenAI(model="gpt-4o-mini", temperature=0.2, language="vi", max_tokens=4000, timeout=300),
}

