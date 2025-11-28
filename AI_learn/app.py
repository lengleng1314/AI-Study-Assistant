
import streamlit as st
import chromadb
from chromadb.utils import embedding_functions
from openai import OpenAI
import os
import base64
import re
import time

# ================= 配置区 =================
API_KEY = "请填入你的Key" # ★★★ 记得换成你的 Key
BASE_URL = "https://api.deepseek.com"

DB_PATH = "C:/Users/Admin/PycharmProjects/PythonProject/AI_learn/my_vector_db_2"
MODEL_PATH = "C:/Users/Admin/PycharmProjects/PythonProject/AI_learn/my_model_cn"
IMAGE_ROOT = os.path.join(os.getcwd(), "data")

# ================= 0. 设置页面风格 (必须在第一行) =================
st.set_page_config(
    page_title="智能 题库",
    page_icon="🎓",
    layout="centered", # <--- 改成这个！内容就会自动居中，两边留白
    initial_sidebar_state="expanded"
)


# ================= 1. 注入自定义 CSS (高级感的来源) =================
def inject_custom_css():
    st.markdown("""
    <style>
        /* 1. 隐藏默认的菜单和页脚 */
        #MainMenu {visibility: hidden;}
        footer {visibility: hidden;}
        header {visibility: hidden;}

        /* 2. 聊天输入框美化 */
        .stTextInput > div > div > input {
            border-radius: 20px;
        }

        /* 3. 侧边栏参考资料卡片样式 */
        .reference-card {
            background-color: white;
            border-radius: 10px;
            padding: 15px;
            margin-bottom: 15px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.05);
            border-left: 5px solid #4F8BF9; /* 左侧蓝色装饰条 */
            transition: transform 0.2s;
        }
        .reference-card:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 12px rgba(0,0,0,0.1);
        }
        .ref-title {
            font-weight: bold;
            color: #4F8BF9;
            font-size: 0.9em;
            margin-bottom: 5px;
        }
        .ref-content {
            font-size: 0.85em;
            color: #555;
        }

        /* 4. 标题样式 */
        .main-title {
            text-align: center;
            font-size: 2.5em;
            font-weight: 700;
            background: -webkit-linear-gradient(45deg, #4F8BF9, #9B5DE5);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 20px;
        }
    </style>
    """, unsafe_allow_html=True)


inject_custom_css()


# ================= 2. 工具函数 (逻辑不变) =================
def replace_images_with_base64(text, base_path):
    pattern = r'<img[^>]+src="([^">]+)"'

    def replacement(match):
        img_path = match.group(1)
        if img_path.startswith("http://") or img_path.startswith("https://"):
            return match.group(0)
        full_path = os.path.join(base_path, img_path)
        if os.path.exists(full_path):
            try:
                with open(full_path, "rb") as f:
                    data = f.read()
                    encoded = base64.b64encode(data).decode()
                    ext = img_path.split('.')[-1]
                    return f'src="data:image/{ext};base64,{encoded}"'
            except:
                return match.group(0)
        return match.group(0)

    new_text = text
    matches = re.findall(pattern, text)
    for img_path in matches:
        if img_path.startswith("http"): continue
        full_path = os.path.join(base_path, img_path)
        if os.path.exists(full_path):
            with open(full_path, "rb") as f:
                encoded = base64.b64encode(f.read()).decode()
                ext = img_path.split('.')[-1]
                new_src = f"data:image/{ext};base64,{encoded}"
                new_text = new_text.replace(img_path, new_src)
    return new_text


# ================= 3. 初始化资源 =================
@st.cache_resource
def get_db():
    ef = embedding_functions.SentenceTransformerEmbeddingFunction(model_name=MODEL_PATH)
    client = chromadb.PersistentClient(path=DB_PATH)
    return client.get_collection(name="exam_collection", embedding_function=ef)


try:
    collection = get_db()
except:
    st.error("⚠️ 数据库未连接，请先运行 1_build_db.py")
    st.stop()

client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

# ================= 4. 界面主体 =================

# 顶部标题 (使用自定义CSS类)
st.markdown('<div class="main-title">🎓 小李智能题库欢迎您</div>', unsafe_allow_html=True)

# 侧边栏布局
with st.sidebar:
    st.image("https://img.icons8.com/color/96/artificial-intelligence.png", width=80)
    st.markdown("### 🤖 助教控制台")
    st.markdown("---")

    # 添加一个清空历史的按钮
    if st.button("🗑️ 清空对话历史", use_container_width=True):
        st.session_state["messages"] = [
            {"role": "assistant", "content": "你好！我是你的 AI 助教。新的对话开始了，请问有什么可以帮您？"}]
        st.rerun()

    st.markdown("---")
    st.markdown("### 📚 知识库引用")
    # 这里先放一个占位符，等搜到结果后再填充
    sidebar_placeholder = st.empty()

# 初始化对话
if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {"role": "assistant", "content": "你好！我是你的 AI 助教。我可以解答数学、物理等理科题目，并展示相关公式和图片。"}]

# 显示聊天历史
for msg in st.session_state.messages:
    # 动态选择头像
    avatar = "🧑‍💻" if msg["role"] == "user" else "🤖"
    with st.chat_message(msg["role"], avatar=avatar):
        # 处理图片
        content = replace_images_with_base64(msg["content"], IMAGE_ROOT)
        st.markdown(content, unsafe_allow_html=True)

# 处理输入
if user_input := st.chat_input("请输入题目或知识点..."):
    # 1. 用户消息上屏
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user", avatar="🧑‍💻"):
        st.markdown(user_input)

    # 2. 检索逻辑
    if collection:
        results = collection.query(query_texts=[user_input], n_results=2)  # 只要最准的2个，保持界面清爽

        # 准备侧边栏内容 (生成 HTML 卡片)
        sidebar_html = ""
        context_str_for_ai = ""

        if results['documents']:
            for i, doc in enumerate(results['documents'][0]):
                src = results['metadatas'][0][i]['source']
                # 处理侧边栏里的图片
                doc_processed = replace_images_with_base64(doc, IMAGE_ROOT)

                # 拼接 HTML 卡片
                sidebar_html += f"""
                <div class="reference-card">
                    <div class="ref-title">📄 来源: {src}</div>
                    <div class="ref-content">{doc_processed}</div>
                </div>
                """

                context_str_for_ai += f"【资料{i + 1}】\n{doc}\n\n"

        # 更新侧边栏
        if sidebar_html:
            sidebar_placeholder.markdown(sidebar_html, unsafe_allow_html=True)
        else:
            sidebar_placeholder.info("本次回答基于通用知识，未在题库找到相关资料。")

        # 3. AI 生成
        system_prompt = """
        你是一名金牌理科辅导老师。请根据【参考资料】回答学生问题。

        【排版美学要求】：
        1. 结构清晰：多使用列表、粗体。
        2. 公式完美：行内用 $...$，独行用 $$...$$。
        3. 语气专业且亲切。
        """

        full_prompt = f"【参考资料】:\n{context_str_for_ai}\n\n【学生问题】:\n{user_input}"

        with st.chat_message("assistant", avatar="🤖"):
            message_placeholder = st.empty()
            full_response = ""

            # 使用 Spinner 代替原来的文字提示，更高级
            with st.spinner("🧠 大脑正在高速运转..."):
                try:
                    stream = client.chat.completions.create(
                        model="deepseek-chat",
                        messages=[{"role": "system", "content": system_prompt},
                                  {"role": "user", "content": full_prompt}],
                        stream=True,
                        temperature=0.3
                    )

                    for chunk in stream:
                        if chunk.choices[0].delta.content:
                            full_response += chunk.choices[0].delta.content
                            message_placeholder.markdown(full_response + "▌", unsafe_allow_html=True)

                    # 最终处理图片并显示
                    final_content = replace_images_with_base64(full_response, IMAGE_ROOT)
                    message_placeholder.markdown(final_content, unsafe_allow_html=True)

                    st.session_state.messages.append({"role": "assistant", "content": full_response})

                except Exception as e:
                    st.error(f"连接出错: {e}")