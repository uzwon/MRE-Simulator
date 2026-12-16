import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go


# 전처리된 MRE 데이터 불러오기
@st.cache_data
def load_mre_data(file):

    with np.load(file, allow_pickle=False) as data:

        magnitude = data["magnitude"]
        storage = data["storage_kpa"]
        loss = data["loss_kpa"]

    if not (
        magnitude.shape == storage.shape == loss.shape
        and magnitude.ndim == 3
    ):
        raise ValueError("데이터 배열의 크기가 일치하지 않습니다.")

    return magnitude, storage, loss


# 의료 영상 시각화 함수
def create_image(
    image,
    title,
    colorscale,
    unit,
    zmin=None,
    zmax=None,
    show_scale=True,
    roi=None
):

    fig = go.Figure(
        go.Heatmap(
            z=image,
            colorscale=colorscale,
            zmin=zmin,
            zmax=zmax,
            showscale=show_scale,
            colorbar=dict(title=unit),
            hoverongaps=False,
            hovertemplate=(
                "열: %{x}<br>"
                "행: %{y}<br>"
                "값: %{z:.3f} "
                + unit
                + "<extra></extra>"
            )
        )
    )

    # 관심 영역 경계 표시
    if roi is not None:

        x1, x2, y1, y2 = roi

        fig.add_shape(
            type="rect",
            x0=x1 - 0.5,
            x1=x2 + 0.5,
            y0=y1 - 0.5,
            y1=y2 + 0.5,
            line=dict(
                color="#FFDD57",
                width=2,
                dash="dash"
            )
        )

    fig.update_layout(
        title=dict(text=title, x=0.5),
        template="plotly_dark",
        paper_bgcolor="#101820",
        plot_bgcolor="#101820",
        height=360,
        margin=dict(l=10, r=10, t=45, b=10)
    )

    fig.update_xaxes(
        visible=False,
        constrain="domain"
    )

    fig.update_yaxes(
        visible=False,
        autorange="reversed",
        scaleanchor="x",
        scaleratio=1
    )

    return fig


def show_real_mre():

    st.title("실제 뇌 MRE 연구 데이터 분석")

    st.markdown("""
    공개된 자기공명 탄성영상 연구 데이터를 활용하여
    뇌의 MRI 신호와 조직 물성 분포를 관찰하고,
    저장 탄성률 및 손실 탄성률을 정량적으로 분석합니다.
    """)

    st.divider()

    # 1. 데이터 업로드
    st.subheader("1. 실제 MRE 데이터 불러오기")

    uploaded_file = st.file_uploader(
        "전처리된 뇌 MRE 데이터 파일을 업로드하세요.",
        type=["npz"]
    )

    if uploaded_file is None:

        st.info(
            "brain_mre_processed.npz 파일을 "
            "업로드하면 분석을 시작할 수 있습니다."
        )

        return

    try:

        magnitude, storage, loss = load_mre_data(
            uploaded_file
        )

    except Exception as e:

        st.error(f"데이터를 불러올 수 없습니다: {e}")

        return

    st.success("실제 MRE 데이터를 정상적으로 불러왔습니다.")

    col1, col2, col3 = st.columns(3)

    col1.metric("영상 높이", magnitude.shape[0])
    col2.metric("영상 너비", magnitude.shape[1])
    col3.metric("배열 단면 수", magnitude.shape[2])

    st.divider()

    # 2. 뇌 단면 선택
    st.subheader("2. 뇌 단면 선택")

    slice_number = st.slider(
        "표시할 단면",
        1,
        magnitude.shape[2],
        magnitude.shape[2] // 2
    )

    index = slice_number - 1

    mag_slice = magnitude[:, :, index]
    storage_slice = storage[:, :, index]
    loss_slice = loss[:, :, index]

    # 3. 분석 대상 영역 설정
    st.subheader("3. 분석 조건 설정")

    threshold = st.slider(
        "MRI 신호 제외 기준 (%)",
        0, 50, 10, 1
    )

    st.caption(
        "신호가 약한 영역을 분석에서 제외하기 위한 "
        "교육용 기준입니다. 실제 뇌 조직 분할은 아닙니다."
    )

    finite_mag = magnitude[
        np.isfinite(magnitude)
    ]

    reference = np.percentile(finite_mag, 99)

    mask = (
        np.isfinite(mag_slice)
        & np.isfinite(storage_slice)
        & np.isfinite(loss_slice)
        & (storage_slice > 0)
        & (loss_slice >= 0)
        & (mag_slice >= reference * threshold / 100)
    )

    # 관심 영역 설정
    rows, cols = mag_slice.shape

    col1, col2 = st.columns(2)

    with col1:

        x_range = st.slider(
            "관심 영역의 열 범위",
            0, cols - 1,
            (cols // 4, cols * 3 // 4)
        )

    with col2:

        y_range = st.slider(
            "관심 영역의 행 범위",
            0, rows - 1,
            (rows // 4, rows * 3 // 4)
        )

    x1, x2 = x_range
    y1, y2 = y_range

    roi = (x1, x2, y1, y2)

    roi_mask = np.zeros(
        mag_slice.shape,
        dtype=bool
    )

    roi_mask[
        y1:y2 + 1,
        x1:x2 + 1
    ] = True

    roi_mask = roi_mask & mask

    # 4. 점탄성 물리량 계산
    storage_map = np.where(
        mask, storage_slice, np.nan
    )

    loss_map = np.where(
        mask, loss_slice, np.nan
    )

    modulus_map = np.sqrt(
        storage_map ** 2 + loss_map ** 2
    )

    tan_delta_map = np.divide(
        loss_map,
        storage_map,
        out=np.full_like(storage_map, np.nan),
        where=np.isfinite(storage_map)
        & (storage_map > 0)
    )

    st.divider()

    # 5. 실제 MRI 및 MRE 시각화
    st.subheader("4. 실제 뇌 MRI 및 MRE 영상")

    col1, col2, col3 = st.columns(3)

    with col1:

        fig = create_image(
            mag_slice,
            "MRI 신호 크기 영상",
            "Gray",
            "",
            zmin=0,
            zmax=reference,
            show_scale=False,
            roi=roi
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
            key="real_mri"
        )

    with col2:

        fig = create_image(
            storage_map,
            "저장 탄성률 G′",
            "Turbo",
            "kPa",
            zmin=0,
            zmax=5,
            roi=roi
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
            key="storage_map"
        )

    with col3:

        fig = create_image(
            loss_map,
            "손실 탄성률 G″",
            "Turbo",
            "kPa",
            zmin=0,
            zmax=2.5,
            roi=roi
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
            key="loss_map"
        )

    st.caption(
        "노란색 점선은 선택한 관심 영역을 나타냅니다. "
        "영상 방향은 원본 배열의 행과 열을 기준으로 표시합니다."
    )

    st.divider()

    # 6. 추가 물성 영상
    st.subheader("5. 점탄성 물리량 분석")

    col1, col2 = st.columns(2)

    with col1:

        fig = create_image(
            modulus_map,
            "복소 전단 탄성률 크기 |G*|",
            "Turbo",
            "kPa",
            zmin=0,
            zmax=6,
            roi=roi
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
            key="modulus_map"
        )

        st.latex(
            r"|G^*|=\sqrt{(G')^2+(G'')^2}"
        )

    with col2:

        fig = create_image(
            tan_delta_map,
            "손실 탄젠트 tan δ",
            "Viridis",
            "",
            zmin=0,
            roi=roi
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
            key="tan_delta_map"
        )

        st.latex(
            r"\tan\delta=\frac{G''}{G'}"
        )

    st.divider()

    # 7. 관심 영역 통계 분석
    st.subheader("6. 관심 영역 정량 분석")

    if not np.any(roi_mask):

        st.warning(
            "관심 영역에 유효한 데이터가 없습니다. "
            "관심 영역이나 신호 제외 기준을 조절해 주세요."
        )

        return

    metrics = {
        "저장 탄성률 (kPa)": storage_map,
        "손실 탄성률 (kPa)": loss_map,
        "복소 탄성률 크기 (kPa)": modulus_map,
        "손실 탄젠트": tan_delta_map
    }

    results = []

    for name, image in metrics.items():

        values = image[roi_mask]
        values = values[np.isfinite(values)]

        if len(values) == 0:
            continue

        results.append({
            "물리량": name,
            "평균": np.mean(values),
            "중앙값": np.median(values),
            "최솟값": np.min(values),
            "최댓값": np.max(values),
            "표준편차": np.std(values)
        })

    df = pd.DataFrame(results)

    st.metric(
        "유효 분석 지점 수",
        int(np.count_nonzero(roi_mask))
    )

    st.dataframe(
        df.round(4),
        hide_index=True,
        use_container_width=True
    )

    st.divider()

    # 8. 조직 물성 분포 그래프
    st.subheader("7. 물성 분포 그래프")

    selected_metric = st.selectbox(
        "분석할 물리량",
        list(metrics.keys())
    )

    values = metrics[selected_metric][roi_mask]
    values = values[np.isfinite(values)]

    fig = go.Figure(
        go.Histogram(
            x=values,
            nbinsx=30,
            marker_color="#269DAB"
        )
    )

    fig.update_layout(
        title=f"{selected_metric} 분포",
        xaxis_title=selected_metric,
        yaxis_title="데이터 지점 수",
        template="plotly_white",
        height=400
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # 9. 분석 데이터 다운로드
    st.subheader("8. 분석 데이터 다운로드")

    df.insert(0, "단면 번호", slice_number)

    df["관심 영역 열 범위"] = f"{x1}-{x2}"
    df["관심 영역 행 범위"] = f"{y1}-{y2}"
    df["신호 제외 기준 (%)"] = threshold

    st.download_button(
        label="관심 영역 통계 CSV 다운로드",
        data=df.to_csv(index=False).encode("utf-8-sig"),
        file_name=f"mre_slice_{slice_number}_analysis.csv",
        mime="text/csv"
    )

    row_indices, col_indices = np.where(roi_mask)

    point_data = pd.DataFrame({
        "단면": slice_number,
        "행": row_indices,
        "열": col_indices,
        "MRI 신호": mag_slice[roi_mask],
        "저장 탄성률 (kPa)": storage_map[roi_mask],
        "손실 탄성률 (kPa)": loss_map[roi_mask],
        "복소 탄성률 크기 (kPa)": modulus_map[roi_mask],
        "손실 탄젠트": tan_delta_map[roi_mask]
    })

    st.download_button(
        label="관심 영역 좌표별 데이터 다운로드",
        data=point_data.to_csv(
            index=False
        ).encode("utf-8-sig"),
        file_name=f"mre_slice_{slice_number}_points.csv",
        mime="text/csv"
    )

    st.divider()

    # 10. 물리학적 의미
    st.subheader("9. 물리학적 의미")

    st.markdown("""
    **저장 탄성률(G′)**

    조직의 변형 과정에서 탄성 에너지를
    저장하는 능력을 나타냅니다.

    **손실 탄성률(G″)**

    조직이 변형되는 과정에서 점성에 의해
    에너지가 소산되는 특성을 나타냅니다.

    **복소 전단 탄성률(G*)**

    조직의 탄성 및 점성 특성을 함께 표현하는 물리량입니다.

    **손실 탄젠트(tan δ)**

    저장 탄성률에 대한 손실 탄성률의 비율로,
    탄성 에너지 저장에 대한 에너지 소산의
    상대적인 정도를 파악할 수 있습니다.
    """)

    st.divider()

    # 11. 연구 데이터 출처
    st.subheader("10. 연구 데이터 출처")

    st.markdown("""
    - MR elastography datasets including phantom,
      liver, and brain (Scientific Data, 2025)
    - [연구 논문](https://www.nature.com/articles/s41597-025-05968-9)
    - [공개 연구 데이터](https://www.scidb.cn/en/s/eYFnie)
    """)

    st.info(
        "본 프로그램은 공개 연구진의 MRE 역산 결과를 "
        "시각화하고 분석합니다. 원시 MRI 신호로부터 "
        "탄성률을 직접 복원하는 프로그램은 아닙니다."
    )

    st.warning(
        "본 프로그램은 교육 및 탐구 목적이며, "
        "질환의 진단이나 환자 상태 판단에 사용할 수 없습니다."
    )
