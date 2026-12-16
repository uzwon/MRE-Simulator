import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go


def show_error_analysis():

    st.title("측정 오차 분석")

    st.markdown("""
    전단파의 속력과 매질의 밀도를 측정하는 과정에서
    발생하는 오차가 전단 탄성률 추정 결과에
    어떤 영향을 미치는지 분석합니다.
    """)

    st.divider()

    # 1. 기준 물리량 설정
    st.subheader("1. 기준 물리량 설정")

    col1, col2 = st.columns(2)

    with col1:

        true_G = st.slider(
            "기준 전단 탄성률 (kPa)",
            0.5, 16.0, 4.0, 0.5
        )

    with col2:

        true_rho = st.slider(
            "기준 매질 밀도 (kg/m³)",
            900, 1200, 1000, 10
        )

    true_v = np.sqrt(
        true_G * 1000 / true_rho
    )

    st.metric(
        "기준 전단파 속력",
        f"{true_v:.4f} m/s"
    )

    st.divider()

    # 2. 측정 오차 설정
    st.subheader("2. 가상 측정 오차 설정")

    col1, col2 = st.columns(2)

    with col1:

        velocity_error = st.slider(
            "전단파 속력 측정 오차 (%)",
            -20, 20, 10, 1
        )

    with col2:

        density_error = st.slider(
            "매질 밀도 측정 오차 (%)",
            -20, 20, 0, 1
        )

    measured_v = true_v * (
        1 + velocity_error / 100
    )

    measured_rho = true_rho * (
        1 + density_error / 100
    )

    estimated_G = (
        measured_rho * measured_v ** 2
    ) / 1000

    G_error = (
        (estimated_G - true_G) / true_G
    ) * 100

    st.divider()

    # 3. 탄성률 추정 결과
    st.subheader("3. 전단 탄성률 추정 결과")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "기준 탄성률",
        f"{true_G:.3f} kPa"
    )

    col2.metric(
        "추정 탄성률",
        f"{estimated_G:.3f} kPa"
    )

    col3.metric(
        "탄성률 추정 오차",
        f"{G_error:+.2f}%"
    )

    comparison = pd.DataFrame({
        "물리량": [
            "전단파 속력 (m/s)",
            "매질 밀도 (kg/m³)",
            "전단 탄성률 (kPa)"
        ],
        "기준값": [
            true_v,
            true_rho,
            true_G
        ],
        "측정 및 추정값": [
            measured_v,
            measured_rho,
            estimated_G
        ],
        "상대 오차 (%)": [
            velocity_error,
            density_error,
            G_error
        ]
    })

    st.dataframe(
        comparison.round(4),
        hide_index=True,
        use_container_width=True
    )

    st.divider()

    # 4. 물리학적 계산 과정
    st.subheader("4. 오차 계산 원리")

    st.markdown("**전단 탄성률 추정식**")

    st.latex(r"G=\rho v^2")

    st.latex(
        rf"G_{{est}}="
        rf"{measured_rho:.2f}"
        rf"\times {measured_v:.4f}^2"
        rf"\approx {estimated_G * 1000:.2f}"
        r"\,\mathrm{Pa}"
    )

    st.markdown("**전단 탄성률 상대 오차**")

    st.latex(
        r"\frac{G_{est}-G_{true}}{G_{true}}"
        r"\times 100"
    )

    st.latex(
        rf"\frac{{{estimated_G:.4f}-{true_G:.4f}}}"
        rf"{{{true_G:.4f}}}\times100"
        rf"\approx {G_error:.2f}\%"
    )

    st.markdown("**속력 및 밀도의 오차 전파 관계**")

    st.latex(
        r"\frac{G_{est}}{G_{true}}"
        r"=(1+\varepsilon_\rho)"
        r"(1+\varepsilon_v)^2"
    )

    st.caption(
        "ε는 백분율을 100으로 나눈 상대 오차입니다."
    )

    st.divider()

    # 5. 오차 변화 그래프
    st.subheader("5. 측정 오차에 따른 탄성률 오차")

    errors = np.linspace(-20, 20, 81)

    velocity_only = (
        (1 + errors / 100) ** 2 - 1
    ) * 100

    density_only = errors

    combined = (
        (1 + density_error / 100)
        * (1 + errors / 100) ** 2
        - 1
    ) * 100

    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=errors,
            y=velocity_only,
            mode="lines",
            name="속력에만 오차 발생",
            line=dict(
                color="#269DAB",
                width=3
            )
        )
    )

    fig.add_trace(
        go.Scatter(
            x=errors,
            y=density_only,
            mode="lines",
            name="밀도에만 오차 발생",
            line=dict(
                color="#8B80D1",
                width=3,
                dash="dot"
            )
        )
    )

    fig.add_trace(
        go.Scatter(
            x=errors,
            y=combined,
            mode="lines",
            name=f"밀도 오차 {density_error}% 고정",
            line=dict(
                color="#E59B58",
                width=2,
                dash="dash"
            )
        )
    )

    fig.add_trace(
        go.Scatter(
            x=[velocity_error],
            y=[G_error],
            mode="markers",
            name="현재 설정값",
            marker=dict(
                size=12,
                color="#D95757"
            )
        )
    )

    fig.add_hline(
        y=0,
        line_dash="dot"
    )

    fig.update_layout(
        xaxis_title="변화시킨 물리량의 측정 오차 (%)",
        yaxis_title="탄성률 추정 오차 (%)",
        template="plotly_white",
        height=450,
        hovermode="x unified"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.divider()

    # 6. 두 오차의 결합 효과
    st.subheader("6. 속력·밀도 오차 결합 분석")

    velocity_errors = np.arange(-20, 21, 1)
    density_errors = np.arange(-20, 21, 1)

    V, R = np.meshgrid(
        velocity_errors,
        density_errors
    )

    error_map = (
        (1 + R / 100)
        * (1 + V / 100) ** 2
        - 1
    ) * 100

    fig = go.Figure(
        go.Heatmap(
            x=velocity_errors,
            y=density_errors,
            z=error_map,
            colorscale="RdBu_r",
            zmid=0,
            colorbar=dict(
                title="추정 오차 (%)"
            ),
            hovertemplate=(
                "속력 오차: %{x}%<br>"
                "밀도 오차: %{y}%<br>"
                "탄성률 오차: %{z:.2f}%"
                "<extra></extra>"
            )
        )
    )

    fig.add_trace(
        go.Scatter(
            x=[velocity_error],
            y=[density_error],
            mode="markers",
            marker=dict(
                size=12,
                color="black",
                symbol="x"
            ),
            name="현재 설정값"
        )
    )

    fig.update_layout(
        xaxis_title="속력 측정 오차 (%)",
        yaxis_title="밀도 측정 오차 (%)",
        height=500,
        template="plotly_white"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.caption(
        "붉은색은 탄성률의 과대 추정, "
        "푸른색은 과소 추정을 의미합니다."
    )

    st.divider()

    # 7. 오차 분석 데이터
    st.subheader("7. 오차 분석 데이터")

    df = pd.DataFrame({
        "측정 오차 (%)": errors,
        "속력 단독 탄성률 오차 (%)": velocity_only,
        "밀도 단독 탄성률 오차 (%)": density_only,
        "복합 탄성률 오차 (%)": combined
    })

    st.dataframe(
        df.round(4),
        hide_index=True,
        use_container_width=True
    )

    st.download_button(
        "오차 분석 데이터 CSV 다운로드",
        data=df.to_csv(index=False).encode("utf-8-sig"),
        file_name="mre_error_analysis.csv",
        mime="text/csv"
    )

    st.divider()

    # 8. 물리학적 해석
    st.subheader("8. 탐구 결과 해석")

    st.markdown("""
    - 전단 탄성률은 밀도에 정비례하므로
      밀도의 상대 오차가 탄성률에 선형적으로 반영됩니다.

    - 전단 탄성률은 전단파 속력의 제곱에 비례하므로
      속력의 측정 오차는 비선형적으로 반영됩니다.

    - 작은 오차 범위에서는 속력의 상대 오차가
      탄성률의 상대 오차에 약 두 배로 반영됩니다.

    - 속력과 밀도의 측정 오차가 동시에 발생하면
      두 오차가 서로 증폭되거나 일부 상쇄될 수 있습니다.
    """)

    st.latex(
        r"\varepsilon_G"
        r"\approx\varepsilon_\rho"
        r"+2\varepsilon_v"
    )

    st.info(
        "이 근사식은 상대 오차가 충분히 작은 경우에 "
        "적용할 수 있습니다."
    )

    st.warning(
        "본 분석은 이상적인 선형 탄성 매질에서의 "
        "가상 측정 오차 분석입니다. "
        "실제 MRE 장비의 측정 정확도나 임상적 "
        "진단 신뢰도를 검증한 결과는 아닙니다."
    )
