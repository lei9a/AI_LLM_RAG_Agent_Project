import streamlit as st
from agent.react_agent import ReactAgent

st.set_page_config(page_title="智能客服助手", page_icon="🤖", layout="wide")

# 初始化 Agent（只初始化一次）
if "agent" not in st.session_state:
    with st.spinner("正在初始化智能客服，请稍候..."):
        st.session_state.agent = ReactAgent()

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---- 侧边栏 ----
with st.sidebar:
    st.title("🤖 智能客服助手")
    st.caption("扫地机器人 · 扫拖一体机器人")
    st.divider()

    st.markdown(
        "### 我能做什么\n"
        "- 🔍 产品问答与选购指南\n"
        "- 🔧 故障排除与维护保养\n"
        "- 🌤️ 天气与使用环境建议\n"
        "- 📊 个人使用报告生成\n"
    )
    st.divider()

    if st.button("🗑️ 清空对话", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# ---- 主聊天区域 ----
st.markdown(
    '<h3 style="text-align:center; color:#4A90D9;">💬 扫地机器人智能客服</h3>',
    unsafe_allow_html=True,
)

# 渲染历史消息
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# 用户输入
if prompt := st.chat_input("请输入您的问题，例如：扫地机器人怎么保养？"):
    # 显示用户消息
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 流式输出助手回复
    with st.chat_message("assistant"):
        response_placeholder = st.empty()
        full_response = ""
        for chunk in st.session_state.agent.execute_stream(prompt):
            full_response += chunk
            response_placeholder.markdown(full_response)

    st.session_state.messages.append({"role": "assistant", "content": full_response})
