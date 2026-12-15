import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go


def show_elastogram():

    st.title("가상 뇌 조직 탄성지도")

    st.markdown("""
    자기공명 탄성영상(MRE)의 조직 물성 영상화 원리를
    단순화한 시뮬레이션입니다.

    가상 뇌 조직의 전단 탄성률을 설정하고,
    조직별 전단파 속력과 파장 분포를 비교할 수 있습니다.
    """)

    st.divider()

    # 1. 조직 물성 설정
    st.subheader("1. 가상 조직 조건 설정")

    col1, col2 = st.columns(2)

    with col1:

        normal_G = st.slider(
            "주변 조직 전단 탄성률 (kPa)",
            0.5, 16.0, 2.0, 0.5
        )

        region_G = st.slider(
            "관심 영역 전단 탄성률 (kPa)",
            0.5, 16.0, 6.0, 0.5
        )

    with col2:

        rho = st.slider(
            "매질의 밀도 (kg/m³)",
            900, 1200, 1000, 10
        )

        f = st.slider(
            "진동수 (Hz)",
            20, 100, 50, 5
        )

    st.divider()

    # 2. 관심 영역 설정
    st.subheader("2. 관심 영역 설정")

    col1, col2, col3 = st.columns(3)

    with col1:

        radius = st.slider(
            "관심 영역 반지름 (cm)",
            0.5, 3.0, 1.8, 0.1
        )

    with col2:

        center_x = st.slider(
            "좌우 위치 (cm)",
            -4.0, 4.0, 2.5, 0.1
        )

    with col3:

        center_y = st.slider(
            "상하 위치 (cm)",
            -3.0, 3.0, 0.5, 0.1
        )

    # 3. 가상 조직 좌표 생성
    x = np.linspace(-9, 9, 220)
    y = np.linspace(-7, 7, 200)

    X, Y = np.meshgrid(x, y)

    # 좌우 반구를 단순화한 타원형 뇌 조직 모형
    left_brain = (
        ((X + 3.0) / 4.8) ** 2
        + (Y / 5.8) ** 2
    ) <= 1

    right_brain = (
        ((X - 3.0) / 4.8) ** 2
        + (Y / 5.8) ** 2
    ) <= 1

    brain_mask = left_brain | right_brain

    # 관심 영역 생성
    region_mask = (
        (X - center_x) ** 2
        + (Y - center_y) ** 2
        <= radius ** 2
    ) & brain_mask

    # 탄성률 분포 생성
    G_map = np.full(X.shape, np.nan)

    G_map[brain_mask] = normal_G
    G_map[region_mask] = region_G

    # 전단파 속력 및 파장 계산
    velocity_map = np.sqrt(G_map * 1000 / rho)

    wavelength_map = velocity_map / f * 100

    # 이론적 탄성률 역산
    estimated_G_map = (
        rho * (f * wavelength_map / 100) ** 2
    ) / 1000

    st.divider()

    # 4. 영상 종류 선택
    st.subheader("3. 가상 조직 물성 영상")

    map_type = st.radio(
        "표시할 물리량",
        [
            "전단 탄성률",
            "전단파 속력",
            "파장",
            "역산한 전단 탄성률"
        ],
        horizontal=True
    )

    if map_type == "전단 탄성률":

        selected_map = G_map
        unit = "kPa"
        zmin = 0.5
        zmax = 16.0

    elif map_type == "전단파 속력":

        selected_map = velocity_map
        unit = "m/s"
        zmin = np.sqrt(500 / rho)
        zmax = np.sqrt(16000 / rho)

    elif map_type == "파장":

        selected_map = wavelength_map
        unit = "cm"
        zmin = np.sqrt(500 / rho) / f * 100
        zmax = np.sqrt(16000 / rho) / f * 100

    else:

        selected_map = estimated_G_map
        unit = "kPa"
        zmin = 0.5
        zmax = 16.0

    # 5. 탄성지도 시각화
    fig = go.Figure()

    fig.add_trace(
        go.Heatmap(
            x=x,
            y=y,
            z=selected_map,
            colorscale="Turbo",
            zmin=zmin,
            zmax=zmax,
            colorbar=dict(
                title=unit
            ),
            hoverongaps=False,
            hovertemplate=(
                "X: %{x:.2f} cm<br>"
                "Y: %{y:.2f} cm<br>"
                "측정 모형값: %{z:.3f} "
                + unit
                + "<extra></extra>"
            )
        )
    )

    # 관심 영역의 경계 표시
    fig.add_trace(
        go.Contour(
            x=x,
            y=y,
            z=region_mask.astype(float),
            contours=dict(
                start=0.5,
                end=0.5,
                size=1,
                coloring="none"
            ),
            line=dict(
                color="white",
                width=2,
                dash="dash"
            ),
            showscale=False,
            hoverinfo="skip"
        )
    )

    fig.update_layout(
        title=f"가상 뇌 조직의 {map_type} 분포",
        xaxis_title="좌우 위치 (cm)",
        yaxis_title="상하 위치 (cm)",
        template="plotly_dark",
        paper_bgcolor="#101820",
        plot_bgcolor="#101820",
        height=600,
        showlegend=False
    )

    fig.update_xaxes(
        showgrid=False,
        zeroline=False,
        range=[-9, 9]
    )

    fig.update_yaxes(
        showgrid=False,
        zeroline=False,
        scaleanchor="x",
        scaleratio=1,
        range=[-7, 7]
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displaylogo": False,
            "toImageButtonOptions": {
                "format": "png",
                "filename": "mre_elastogram",
                "scale": 2
            }
        }
    )

    st.caption(
        "그래프의 카메라 아이콘을 누르면 "
        "현재 지도를 PNG 이미지로 저장할 수 있습니다."
    )

    st.caption(
        "색상은 선택한 물리량의 크기를 나타내며, "
        "흰색 점선은 관심 영역의 경계를 의미합니다."
    )

    st.divider()

    # 6. 조직별 물리량 계산
    st.subheader("4. 조직별 물리량 비교")

    normal_v = np.sqrt(normal_G * 1000 / rho)
    region_v = np.sqrt(region_G * 1000 / rho)

    normal_lambda = normal_v / f * 100
    region_lambda = region_v / f * 100

    comparison = pd.DataFrame({
        "물리량": [
            "전단 탄성률 (kPa)",
            "밀도 (kg/m³)",
            "진동수 (Hz)",
            "전단파 속력 (m/s)",
            "파장 (cm)"
        ],
        "주변 조직": [
            normal_G,
            rho,
            f,
            round(normal_v, 4),
            round(normal_lambda, 4)
        ],
        "관심 영역": [
            region_G,
            rho,
            f,
            round(region_v, 4),
            round(region_lambda, 4)
        ]
    })

    st.dataframe(
        comparison,
        hide_index=True,
        use_container_width=True
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "전단 탄성률 비율",
        f"{region_G / normal_G:.2f}배"
    )

    col2.metric(
        "전단파 속력 비율",
        f"{region_v / normal_v:.2f}배"
    )

    col3.metric(
        "파장 비율",
        f"{region_lambda / normal_lambda:.2f}배"
    )

    st.divider()

    # 7. 물리학적 분석
    st.subheader("5. 물리학적 분석")

    st.markdown("**전단파의 전파 속력**")

    st.latex(r"v=\sqrt{\frac{G}{\rho}}")

    st.markdown("**두 조직의 전단파 속력 비율**")

    st.latex(
        r"\frac{v_2}{v_1}"
        r"=\sqrt{\frac{G_2}{G_1}}"
    )

    st.latex(
        rf"\frac{{v_2}}{{v_1}}"
        rf"=\sqrt{{\frac{{{region_G:.1f}}}"
        rf"{{{normal_G:.1f}}}}}"
        rf"={region_v / normal_v:.3f}"
    )

    st.markdown("**파장을 이용한 전단 탄성률 역산**")

    st.latex(r"G=\rho f^2\lambda^2")

    estimated_region_G = (
        rho * (f * region_lambda / 100) ** 2
    ) / 1000

    st.write(
        f"관심 영역에서 이론적으로 역산한 "
        f"전단 탄성률은 {estimated_region_G:.3f} kPa입니다."
    )

    if region_G > normal_G:

        st.success(
            "관심 영역의 전단 탄성률이 주변 조직보다 높으므로 "
            "전단파의 속력이 더 크고, "
            "동일한 진동수에서 파장이 더 깁니다."
        )

    elif region_G < normal_G:

        st.success(
            "관심 영역의 전단 탄성률이 주변 조직보다 낮으므로 "
            "전단파의 속력이 더 작고, "
            "동일한 진동수에서 파장이 더 짧습니다."
        )

    else:

        st.info(
            "두 조직의 탄성률과 밀도가 같으므로 "
            "전단파의 속력 및 파장에 차이가 없습니다."
        )

    st.divider()

    # 8. 데이터 저장
    st.subheader("6. 분석 데이터 다운로드")

    comparison_csv = comparison.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        "조직별 물리량 비교 데이터 다운로드",
        data=comparison_csv,
        file_name="tissue_comparison.csv",
        mime="text/csv"
    )

    map_data = pd.DataFrame({
        "X (cm)": X[brain_mask],
        "Y (cm)": Y[brain_mask],
        "전단 탄성률 (kPa)": G_map[brain_mask],
        "전단파 속력 (m/s)": velocity_map[brain_mask],
        "파장 (cm)": wavelength_map[brain_mask],
        "역산 탄성률 (kPa)": estimated_G_map[brain_mask],
        "관심 영역 여부": region_mask[brain_mask]
    })

    st.download_button(
        "전체 탄성지도 데이터 다운로드",
        data=map_data.to_csv(
            index=False
        ).encode("utf-8-sig"),
        file_name="elastogram_data.csv",
        mime="text/csv"
    )

    st.divider()

    # 9. 시뮬레이션의 한계
    st.subheader("7. 실제 MRE와의 차이")

    st.markdown("""
    실제 MRE는 기계적 진동을 발생시킨 후,
    MRI를 이용해 조직의 미세한 변위를 측정하고,
    역산 알고리즘으로 조직의 물성을 추정합니다.

    본 프로그램은 설정한 탄성률로부터 각 위치의
    전단파 속력과 파장을 이론적으로 계산하는 모형입니다.
    실제 파동의 공간적 전파나 MRI 신호를 재현하지 않습니다.

    따라서 실제 조직의 점탄성, 파동 반사, 굴절,
    감쇠 및 측정 잡음은 반영하지 않습니다.

    역산 결과가 입력값과 일치하는 것은
    동일한 이상적 물리 공식을 사용했기 때문이며,
    실제 MRE의 측정 정확도를 검증한 결과는 아닙니다.
    """)

    st.warning(
        "본 영상은 가상 조직의 물성 분포를 나타낸 것입니다. "
        "실제 뇌 영상 또는 질환 진단 결과가 아닙니다."
    )
