import streamlit as st
from src.rag_logic import load_evidence, get_game_master_response

st.set_page_config(page_title="MysteryScene Master", page_icon="🕵️")

# 세션 상태 초기화 [cite: 112]
if "question_count" not in st.session_state:
    st.session_state.question_count = 0
    st.session_state.current_level = 1
    st.session_state.evidence_db = load_evidence()
    st.session_state.messages = []

st.title("🕵️ MysteryScene: 게임 진행자")
st.caption("사건의 단서를 찾아 진실을 파헤치세요.")

# 사이드바: 게임 상태 표시 [cite: 110]
with st.sidebar:
    st.header("📊 수사 현황")
    st.write(f"누적 질문: {st.session_state.question_count}회")
    st.write(f"현재 허용 레벨: Level {st.session_state.current_level}")
    if st.button("게임 초기화"):
        st.session_state.clear()
        st.rerun()

# 채팅 내역 표시
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# 질문 입력 및 레벨 관리 [cite: 94, 108]
if prompt := st.chat_input("진행자에게 질문하기..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    # 질문 횟수에 따른 단계적 레벨업 
    st.session_state.question_count += 1
    if st.session_state.question_count >= 5:
        st.session_state.current_level = 3
    elif st.session_state.question_count >= 2:
        st.session_state.current_level = 2

    # RAG 응답 생성
    with st.spinner("진행자가 기록을 살피고 있습니다..."):
        response = get_game_master_response(
            prompt, 
            st.session_state.current_level, 
            st.session_state.evidence_db
        )

    st.session_state.messages.append({"role": "assistant", "content": response})
    with st.chat_message("assistant"):
        st.write(response)