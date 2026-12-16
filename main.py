import streamlit as st
from simulation import show_simulation
from analysis import show_analysis
from elastogram import show_elastogram
from real_mre import show_real_mre
from error_analysis import show_error_analysis

# 웹페이지 기본 설정
st.set_page_config(
    page_title="MRE Simulator",
    page_icon="🧠",
    layout="wide"
)

# 사이드바 메뉴
st.sidebar.title("MRE Simulator")

menu = st.sidebar.radio(
    "메뉴 선택",
    [
        "HOME",
        "SIMULATION",
        "ANALYSIS",
        "ELASTOGRAM",
        "REAL MRE",
        "ERROR TEST"
    ]
)

# 메인 화면
if menu == "HOME":

    st.title("MRE Simulator")

    st.subheader(
        "자기공명 탄성영상 조직 물성 추정 시뮬레이터"
    )

    st.markdown("""
    자기공명 탄성영상(MRE)은 MRI와 탄성파를 활용하여
    인체 조직의 물리적 특성을 측정하는 영상 기술입니다.

    이 시뮬레이터에서는 매질의 밀도와 전단 탄성률에 따른
    탄성파의 전파 특성을 분석하고,
    조직의 물성을 추정하는 물리학적 원리를 탐구합니다.

    또한 실제 공개 뇌 MRE 연구 데이터를 활용하여
    인체 조직의 탄성 및 점탄성 특성을 분석합니다.
    """)

    st.divider()

    st.header("핵심 물리학적 원리")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.subheader("전단파의 속력")

        st.latex(r"v=\sqrt{\frac{G}{\rho}}")

    with col2:

        st.subheader("파동의 관계식")

        st.latex(r"v=f\lambda")

    with col3:

        st.subheader("전단 탄성률 추정")

        st.latex(r"G=\rho f^2\lambda^2")

    st.divider()

    st.header("탐구 목표")

    st.markdown("""
    - 매질의 물리적 특성에 따른 탄성파 전파 분석
    - 전단 탄성률과 파동의 속력 사이의 관계 분석
    - 가상 조직의 탄성지도 구현
    - 실제 뇌 MRE 연구 데이터 시각화 및 분석
    - 저장 탄성률과 손실 탄성률을 통한 점탄성 분석
    - 측정 오차에 따른 탄성률 추정 정확도 분석
    """)

    st.info(
        "본 프로그램은 교육 및 탐구 목적의 시뮬레이터로, "
        "실제 의료 진단에 사용할 수 없습니다."
    )

elif menu == "SIMULATION":

    show_simulation()

elif menu == "ANALYSIS":

    show_analysis()

elif menu == "ELASTOGRAM":

    show_elastogram()

elif menu == "REAL MRE":

    show_real_mre()

elif menu == "ERROR TEST":

    show_error_analysis()
