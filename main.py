import streamlit as st

from simulation import show_simulation
from analysis import show_analysis
from elastogram import show_elastogram
from real_mre import show_real_mre
from error_analysis import show_error_analysis

from design import (
    apply_design,
    show_sidebar_brand,
    show_home_banner,
    show_footer
)

# 웹페이지 기본 설정
st.set_page_config(
    page_title="MRE Simulator",
    page_icon="🧠",
    layout="wide"
)

# 공통 디자인 적용
apply_design()

# 사이드바
show_sidebar_brand()

menu = st.sidebar.radio(
    "메뉴 선택",
    [
        "HOME",
        "SIMULATION",
        "ANALYSIS",
        "ELASTOGRAM",
        "REAL MRE",
        "ERROR TEST"
    ],
    label_visibility="collapsed"
)

# 홈 화면
if menu == "HOME":

    show_home_banner()

    st.header("자기공명 탄성영상이란?")

    st.markdown("""
    자기공명 탄성영상(MRE)은 기계적 진동으로 발생한
    탄성파에 의한 조직의 미세한 움직임을 MRI로 측정하고,
    이를 분석하여 조직의 물리적 특성을 추정하는 영상 기술입니다.
    """)

    st.divider()

    st.header("핵심 물리학적 원리")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.subheader("전단파의 속력")

        st.latex(r"v=\sqrt{\frac{G}{\rho}}")

        st.caption(
            "매질의 전단 탄성률과 밀도에 따른 전단파 속력"
        )

    with col2:

        st.subheader("파동의 관계식")

        st.latex(r"v=f\lambda")

        st.caption(
            "파동의 진동수, 파장 및 전파 속력의 관계"
        )

    with col3:

        st.subheader("전단 탄성률 추정")

        st.latex(r"G=\rho f^2\lambda^2")

        st.caption(
            "파동 정보를 이용한 매질의 전단 탄성률 추정"
        )

    st.divider()

    st.header("탐구 기능")

    modules = [
        (
            "SIMULATION",
            "탄성파 전파 시뮬레이션",
            "매질의 물리적 특성에 따른 전단파 속력과 파장 변화 관찰"
        ),
        (
            "ANALYSIS",
            "물리량 관계 분석",
            "독립변인과 통제변인에 따른 물리량 변화 분석"
        ),
        (
            "ELASTOGRAM",
            "가상 조직 탄성지도",
            "가상 조직의 전단 탄성률 및 물성 분포 시각화"
        ),
        (
            "REAL MRE",
            "실제 뇌 MRE 데이터 분석",
            "공개 연구 데이터의 저장 탄성률과 손실 탄성률 분석"
        ),
        (
            "ERROR TEST",
            "측정 오차 분석",
            "속력과 밀도의 측정 오차가 탄성률 추정에 미치는 영향 분석"
        )
    ]

    for name, title, description in modules:

        with st.container(border=True):

            st.subheader(title)

            st.write(description)

    st.divider()

    st.info(
        "본 프로그램은 물리학적 모델링과 공개 연구 데이터 "
        "분석을 위한 교육용 프로그램입니다. "
        "실제 의료 진단에는 사용할 수 없습니다."
    )

# 탄성파 전파 시뮬레이션
elif menu == "SIMULATION":

    show_simulation()

# 물리량 관계 분석
elif menu == "ANALYSIS":

    show_analysis()

# 가상 조직 탄성지도
elif menu == "ELASTOGRAM":

    show_elastogram()

# 실제 뇌 MRE 데이터 분석
elif menu == "REAL MRE":

    show_real_mre()

# 측정 오차 분석
elif menu == "ERROR TEST":

    show_error_analysis()

# 공통 하단 안내
show_footer()
