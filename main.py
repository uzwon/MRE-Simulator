import streamlit as st

from simulation import show_simulation
from analysis import show_analysis
from elastogram import show_elastogram
from real_mre import show_real_mre
from error_analysis import show_error_analysis

from design import (
    apply_design,
    show_sidebar_brand,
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

    # 1. 프로그램 제목 배너
    hero = (
        '<div class="mre-hero">'
        '<div class="mre-hero-title">'
        'MRE Simulator'
        '</div>'
        '<div class="mre-hero-subtitle">'
        'Magnetic Resonance Elastography'
        '</div>'
        '<div class="mre-hero-description">'
        '자기공명 탄성영상 조직 물성 분석 시뮬레이터'
        '</div>'
        '</div>'
    )

    st.markdown(
        hero,
        unsafe_allow_html=True
    )

    # 2. MRI와 MRE의 개념
    st.header("MRI와 MRE란?")

    col1, col2 = st.columns(2)

    with col1:

        with st.container(border=True):

            st.subheader("MRI · 자기공명영상")

            st.caption(
                "Magnetic Resonance Imaging"
            )

            st.markdown("""
            MRI는 강한 자기장과 고주파 전자기파를 이용하여
            인체 내부 수소 원자핵의 자기공명 신호를 측정하고,
            이를 영상으로 구현하는 기술입니다.

            조직마다 나타나는 자기공명 신호의 차이를
            이용하여 인체 내부의 해부학적 구조와
            조직의 특성을 파악할 수 있습니다.
            """)

    with col2:

        with st.container(border=True):

            st.subheader("MRE · 자기공명 탄성영상")

            st.caption(
                "Magnetic Resonance Elastography"
            )

            st.markdown("""
            MRE는 기존 MRI 기술에 탄성파의 전파 원리를
            접목한 특수 영상 기술입니다.

            외부의 기계적 진동을 통해 조직 내부에
            탄성파를 발생시키고, MRI로 조직의 미세한
            움직임을 측정하여 강성 및 점탄성 특성을
            추정합니다.
            """)

    st.divider()

    # 3. MRI와 MRE의 차이
    st.header("MRI와 MRE의 차이")

    st.markdown("""
    | 비교 항목 | MRI | MRE |
    |---|---|---|
    | 명칭 | 자기공명영상 | 자기공명 탄성영상 |
    | 기본 원리 | 수소 원자핵의 자기공명 | 자기공명과 탄성파의 전파 |
    | 주요 측정 대상 | 조직의 자기공명 신호 | 탄성파에 의한 조직의 미세한 변위 |
    | 제공 정보 | 조직의 구조 및 신호 특성 | 조직의 강성 및 점탄성 |
    | 관련 물리 개념 | 자기장, 공명 | 자기장, 공명, 탄성파 |
    | 영상 형태 | 해부학적 영상 등 | 조직의 물성 분포 지도 |
    """)

    st.info(
        "MRE는 MRI와 완전히 별개의 기술이 아니라, "
        "기존 MRI에 기계적 진동과 파동 측정 기술을 "
        "추가하여 조직의 물리적 특성을 분석하는 기술입니다."
    )

    st.divider()

    # 4. MRE 작동 원리
    st.header("MRE의 작동 원리")

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        with st.container(border=True):

            st.subheader("01")

            st.markdown("**기계적 진동 발생**")

            st.write(
                "외부 진동 장치를 통해 조직 내부에 "
                "탄성파를 발생시킵니다."
            )

    with col2:

        with st.container(border=True):

            st.subheader("02")

            st.markdown("**탄성파의 전파**")

            st.write(
                "조직의 물리적 특성에 따라 "
                "탄성파의 전파 양상이 달라집니다."
            )

    with col3:

        with st.container(border=True):

            st.subheader("03")

            st.markdown("**MRI 신호 측정**")

            st.write(
                "탄성파에 의한 조직의 미세한 "
                "움직임을 측정합니다."
            )

    with col4:

        with st.container(border=True):

            st.subheader("04")

            st.markdown("**탄성지도 구현**")

            st.write(
                "측정된 파동 정보를 역산하여 "
                "조직의 물성을 영상화합니다."
            )

    st.divider()

    # 5. 탐구 목적
    st.header("탐구 목적")

    with st.container(border=True):

        st.markdown("""
        1학기에 탐구한 MRI의 자기공명 원리를 바탕으로,
        역학과 에너지 교과에서 학습한 탄성파의 전파 원리를
        접목하여 자기공명 탄성영상(MRE)으로
        탐구를 확장하고자 하였습니다.

        매질의 밀도와 전단 탄성률에 따른 파동의 전파 특성을
        수학적으로 모델링하고, 이를 프로그래밍으로 구현하여
        조직의 물리적 특성을 추정하는 원리를 분석하고자
        하였습니다.

        또한 실제 공개 뇌 MRE 연구 데이터를 활용하여
        생체 조직의 점탄성 특성을 탐구하고,
        물리학적 모델의 적용 가능성과 한계를 고찰하는 것을
        목표로 하였습니다.
        """)

    st.divider()

    # 6. 핵심 물리학적 원리
    st.header("핵심 물리학적 원리")

    col1, col2, col3 = st.columns(3)

    with col1:

        with st.container(border=True):

            st.subheader("전단파의 속력")

            st.latex(
                r"v=\sqrt{\frac{G}{\rho}}"
            )

            st.write(
                "이상적인 탄성 매질에서 전단파의 속력은 "
                "전단 탄성률의 제곱근에 비례하고 "
                "밀도의 제곱근에 반비례합니다."
            )

    with col2:

        with st.container(border=True):

            st.subheader("파동의 관계식")

            st.latex(r"v=f\lambda")

            st.write(
                "파동의 전파 속력은 진동수와 "
                "파장의 곱으로 나타낼 수 있습니다."
            )

    with col3:

        with st.container(border=True):

            st.subheader("전단 탄성률 추정")

            st.latex(
                r"G=\rho f^2\lambda^2"
            )

            st.write(
                "파동의 진동수와 파장을 이용하여 "
                "이상적인 탄성 매질의 전단 탄성률을 "
                "추정할 수 있습니다."
            )

    st.caption(
        "위 식은 균질한 선형 탄성 매질을 가정한 "
        "교육용 물리 모형입니다."
    )

    st.divider()

    # 7. 프로그램 사용법
    st.header("프로그램 사용 방법 및 분석 내용")

    modules = [
        {
            "name": "SIMULATION",
            "title": "탄성파 전파 시뮬레이션",
            "method": (
                "전단 탄성률, 매질의 밀도, "
                "진동수를 조절합니다."
            ),
            "analysis": (
                "매질의 물리적 특성에 따른 전단파의 "
                "전파 속력과 파장 변화를 분석합니다."
            )
        },
        {
            "name": "ANALYSIS",
            "title": "물리량 관계 분석",
            "method": (
                "분석할 물리량과 "
                "통제변인을 선택합니다."
            ),
            "analysis": (
                "물리량 사이의 비례 관계를 그래프와 "
                "수치 데이터를 통해 정량적으로 분석합니다."
            )
        },
        {
            "name": "ELASTOGRAM",
            "title": "가상 조직 탄성지도",
            "method": (
                "주변 조직과 관심 영역의 전단 탄성률, "
                "위치 및 크기를 설정합니다."
            ),
            "analysis": (
                "가상 조직의 탄성률, 전단파 속력 및 "
                "파장 분포를 시각적으로 비교합니다."
            )
        },
        {
            "name": "REAL MRE",
            "title": "실제 뇌 MRE 데이터 분석",
            "method": (
                "brain_mre_processed.npz 파일을 "
                "업로드하고 단면과 관심 영역을 선택합니다."
            ),
            "analysis": (
                "실제 연구 데이터의 저장 탄성률, "
                "손실 탄성률, 복소 전단 탄성률 및 "
                "손실 탄젠트를 분석합니다."
            )
        },
        {
            "name": "ERROR TEST",
            "title": "측정 오차 분석",
            "method": (
                "전단파 속력과 밀도의 "
                "가상 측정 오차를 설정합니다."
            ),
            "analysis": (
                "측정 오차가 탄성률 추정 결과에 "
                "미치는 영향과 오차 전파 특성을 "
                "정량적으로 분석합니다."
            )
        }
    ]

    for module in modules:

        with st.container(border=True):

            st.caption(module["name"])

            st.subheader(module["title"])

            st.markdown("**사용 방법**")

            st.write(module["method"])

            st.markdown("**분석 내용**")

            st.write(module["analysis"])

    st.divider()

    # 8. 실제 연구 데이터
    st.header("실제 뇌 MRE 연구 데이터")

    st.markdown("""
    본 프로그램은 2025년 Scientific Data에 공개된
    MRE 연구 자료를 활용합니다.

    연구진이 제공한 뇌 MRI 신호 크기 영상과
    복소 전단 탄성률 데이터를 전처리하여,
    뇌 단면별 조직 물성 분포를 시각화하고
    정량적으로 분석할 수 있도록 구성하였습니다.
    """)

    st.markdown("""
    - MRI 신호 크기 영상
    - 저장 탄성률(G′)
    - 손실 탄성률(G″)
    - 복소 전단 탄성률의 크기
    - 손실 탄젠트
    """)

    st.markdown("""
    **참고 자료**

    - [연구 논문: MR elastography datasets including phantom, liver, and brain](https://www.nature.com/articles/s41597-025-05968-9)

    - [공개 연구 데이터](https://www.scidb.cn/en/s/eYFnie)
    """)

    st.info(
        "REAL MRE 페이지는 연구진이 제공한 "
        "물성 역산 결과를 분석하며, "
        "MRI 원시 신호로부터 탄성률을 직접 "
        "복원하는 기능은 포함하지 않습니다."
    )

    st.divider()

    # 9. 탐구의 의의
    st.header("탐구의 의의")

    with st.container(border=True):

        st.markdown("""
        교과에서 학습한 탄성파의 전파 원리를
        수학적 모델링과 프로그래밍으로 구현하여
        물리량 사이의 관계를 정량적으로 분석할 수 있도록
        하였습니다.

        또한 실제 뇌 MRE 연구 데이터를 활용하여
        이상적인 탄성 매질 모형과 실제 생체 조직의
        점탄성 특성을 비교하고, 측정 오차가 조직의
        물성 추정에 미치는 영향과 이론적 모델의 한계를
        고찰할 수 있도록 구성하였습니다.

        이를 통해 물리학적 개념을 의학적 문제와 연결하는
        융합적 사고력과 실제 연구 자료를 정량적으로
        분석하는 과학적 탐구 역량을 기르고자 하였습니다.
        """)

    st.divider()

    # 10. 프로그램 안내
    st.info(
        "본 프로그램은 물리학적 모델링과 공개 연구 데이터 "
        "분석을 위한 교육용 시뮬레이터이며, "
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
