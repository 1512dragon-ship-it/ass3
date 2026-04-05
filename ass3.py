import streamlit as st

# 페이지 설정
st.set_page_config(layout="wide")
st.title("모임회비 관리하기")

# 세션 상태 초기화 (입력값 관리용)
if 'total' not in st.session_state:
    st.session_state.total = 0
if 'people' not in st.session_state:
    st.session_state.people = 1
if 'tip' not in st.session_state:
    st.session_state.tip = 10
if 'submitted' not in st.session_state:
    st.session_state.submitted = False


# 초기화 함수
def clear_inputs():
    st.session_state.total = 0
    st.session_state.people = 1
    st.session_state.tip = 10
    st.session_state.submitted = False


# 화면 분할 (왼쪽: 입력, 오른쪽: 결과)
col1, col2 = st.columns(2)

with col1:
    st.subheader("입력")
    # 입력 필드 (session_state와 연결)
    total_amount = st.number_input("총 금액", min_value=0, step=100, key="total")
    people_count = st.number_input("인원수", min_value=1, step=1, key="people")
    tip_percentage = st.slider("팁 비율(%)", 0, 30, key="tip")

    # 버튼 배치
    btn_col1, btn_col2 = st.columns(2)
    with btn_col1:
        if st.button("Submit", use_container_width=True):
            st.session_state.submitted = True
    with btn_col2:
        st.button("Clear", on_click=clear_inputs, use_container_width=True)

with col2:
    st.subheader("계산 결과")
    # Submit 버튼을 눌렀을 때만 결과 계산 및 표시
    if st.session_state.submitted:
        final_total = total_amount + (total_amount * (tip_percentage / 100))
        per_person = final_total / people_count

        # 결과를 텍스트박스(text_input) 형태로 표시 (수정 불가하도록 설정)
        st.text_input("팁 포함 최종 금액", value=f"{final_total:,.0f}원", disabled=True)
        st.text_input("1인당 지불 금액", value=f"{per_person:,.0f}원", disabled=True)
    else:
        st.info("입력 후 Submit 버튼을 눌러주세요.")