import streamlit as st


def apply_design():

    st.markdown("""
    <style>

    /* 전체 글꼴 */
    html, body, [class*="css"] {
        font-family:
            "Pretendard",
            "Noto Sans KR",
            "Malgun Gothic",
            Arial,
            sans-serif;
    }

    /* 전체 화면 */
    .stApp {
        background-color: #F1F5F9;
        color: #102B3F;
    }

    /* 메인 콘텐츠 영역 */
    .block-container {
        max-width: 1450px;
        padding-top: 3rem;
        padding-bottom: 3rem;
        padding-left: 2.5rem;
        padding-right: 2.5rem;
    }

    /* 제목 */
    h1 {
        color: #102B3F !important;
        font-size: 2.5rem !important;
        font-weight: 800 !important;
        letter-spacing: -1.5px;
    }

    h2 {
        color: #102B3F !important;
        font-weight: 700 !important;
        letter-spacing: -0.6px;
    }

    h3 {
        color: #244A60 !important;
        font-weight: 650 !important;
        letter-spacing: -0.4px;
    }

    /* 본문 */
    p {
        line-height: 1.75;
    }

    /* 사이드바 */
    section[data-testid="stSidebar"] {
        background-color: #102B3F;
        border-right: 1px solid #244A60;
    }

    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] label {
        color: #FFFFFF !important;
    }

    section[data-testid="stSidebar"] svg {
        color: #DCE8EE;
    }

    /* 사이드바 메뉴 */
    section[data-testid="stSidebar"]
    div[role="radiogroup"] {
        gap: 7px;
    }

    section[data-testid="stSidebar"]
    div[role="radiogroup"] > label {
        background-color: #1C3A4E;
        padding: 12px 14px;
        border-radius: 8px;
        transition: background-color 0.2s ease;
    }

    section[data-testid="stSidebar"]
    div[role="radiogroup"] > label:hover {
        background-color: #31566B;
    }

    section[data-testid="stSidebar"]
    div[role="radiogroup"] > label:has(input:checked) {
        background-color: #167C89;
    }

    /* 수치 카드 */
    div[data-testid="stMetric"] {
        background-color: #FFFFFF;
        padding: 20px;
        border: 1px solid #DCE6ED;
        border-left: 4px solid #269DAB;
        border-radius: 12px;
        box-shadow: 0 2px 7px rgba(16, 43, 63, 0.04);
    }

    div[data-testid="stMetricLabel"] {
        color: #526D80;
        font-weight: 600;
    }

    div[data-testid="stMetricValue"] {
        color: #102B3F;
        font-size: 2rem;
        font-weight: 750;
    }

    /* 일반 버튼 */
    .stButton > button {
        background-color: #269DAB;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 10px 20px;
        font-weight: 600;
    }

    .stButton > button:hover {
        background-color: #167C89;
        color: white;
    }

    /* 다운로드 버튼 */
    .stDownloadButton > button {
        background-color: #FFFFFF;
        color: #176D79;
        border: 1px solid #269DAB;
        border-radius: 8px;
        font-weight: 600;
    }

    .stDownloadButton > button:hover {
        background-color: #E8F5F6;
        color: #102B3F;
        border-color: #167C89;
    }

    /* 입력 영역 */
    div[data-testid="stFileUploaderDropzone"] {
        background-color: #FFFFFF;
        border: 2px dashed #86A9BA;
        border-radius: 12px;
        padding: 20px;
    }

    div[data-testid="stFileUploaderDropzone"]:hover {
        border-color: #269DAB;
    }

    /* 드롭다운 */
    div[data-testid="stSelectbox"] {
        border-radius: 8px;
    }

    /* 데이터 표 */
    div[data-testid="stDataFrame"] {
        background-color: #FFFFFF;
        border: 1px solid #DCE6ED;
        border-radius: 10px;
        overflow: hidden;
    }

    /* Plotly 그래프 */
    div[data-testid="stPlotlyChart"] {
        background-color: #FFFFFF;
        border: 1px solid #DCE6ED;
        border-radius: 12px;
        padding: 8px;
    }

    /* 안내 메시지 */
    div[data-testid="stAlert"] {
        border-radius: 10px;
    }

    /* 구분선 */
    hr {
        border: none;
        border-top: 1px solid #D6E1E8;
        margin-top: 1.8rem;
        margin-bottom: 1.8rem;
    }

    /* 사이드바 브랜드 */
    .mre-brand {
        padding: 15px 5px 22px 5px;
        margin-bottom: 10px;
        border-bottom: 1px solid #355366;
    }

    .mre-brand-title {
        color: #FFFFFF;
        font-weight: 800;
        font-size: 25px;
        letter-spacing: 1px;
    }

    .mre-brand-subtitle {
        color: #9DBBCB;
        font-size: 11px;
        letter-spacing: 0.5px;
        margin-top: 5px;
    }

    /* 홈 화면 배너 */
    .mre-hero {
        background: linear-gradient(
            120deg,
            #102B3F,
            #1A465D,
            #167C89
        );
        padding: 36px;
        border-radius: 16px;
        color: #FFFFFF;
        margin-bottom: 25px;
    }

    .mre-hero-title {
        font-size: 42px;
        font-weight: 800;
        letter-spacing: -1px;
        line-height: 1.2;
    }

    .mre-hero-subtitle {
        color: #C6E4EA;
        font-size: 15px;
        margin-top: 10px;
    }

    .mre-hero-description {
        color: #FFFFFF;
        font-size: 16px;
        line-height: 1.8;
        margin-top: 20px;
    }

    /* 하단 안내 */
    .mre-footer {
        color: #668FA5;
        font-size: 12px;
        text-align: center;
        padding-top: 30px;
    }

    /* 모바일 화면 */
    @media (max-width: 768px) {

        .block-container {
            padding-left: 1rem;
            padding-right: 1rem;
        }

        .mre-hero {
            padding: 22px;
        }

        .mre-hero-title {
            font-size: 30px;
        }

        div[data-testid="stMetricValue"] {
            font-size: 1.5rem;
        }

    }

    </style>
    """, unsafe_allow_html=True)


def show_sidebar_brand():

    st.sidebar.markdown("""
    <div class="mre-brand">
        <div class="mre-brand-title">
            MRE LAB
        </div>
        <div class="mre-brand-subtitle">
            MAGNETIC RESONANCE ELASTOGRAPHY
        </div>
    </div>
    """, unsafe_allow_html=True)


def show_home_banner():

    st.markdown("""
    <div class="mre-hero">
        <div class="mre-hero-title">
            MRE Simulator
        </div>

        <div class="mre-hero-subtitle">
            Magnetic Resonance Elastography
        </div>

        <div class="mre-hero-description">
            탄성파의 전파 원리를 기반으로 조직의 물리적 특성을
            탐구하고, 실제 뇌 MRE 연구 데이터를 분석하는
            교육용 시뮬레이션 프로그램입니다.
        </div>
    </div>
    """, unsafe_allow_html=True)


def show_footer():

    st.markdown("""
    <div class="mre-footer">
        MRE LAB · Physics & Medical Imaging Research
        <br>
        Educational and Research Purposes Only
    </div>
    """, unsafe_allow_html=True)
