import streamlit as st
import numpy as np
import plotly.graph_objects as go


def show_simulation():
    st.title("탄성파 전파 시뮬레이션")

    st.markdown("""
    매질의 전단 탄성률, 밀도, 진동수를 조절하여
    전단파의 전파 속력과 파장 변화를 관찰할 수 있습니다.
    """)

    st.divider()

    # 물리량 설정
    st.subheader("1. 시뮬레이션 조건 설정")

    col1, col2, col3 = st.columns(3)

    with col1:
        G = st.slider(
            "전단 탄성률 (kPa)",
            0.5, 16.0, 4.0, 0.5
        )

    with col2:
        rho = st.slider(
            "매질의 밀도 (kg/m³)",
            900, 1200, 1000, 10
        )

    with col3:
        f = st.slider(
            "진동수 (Hz)",
            20, 100, 50, 5
        )

    # 전단파 속력과 파장 계산
    G_pa = G * 1000
    v = np.sqrt(G_pa / rho)
    wavelength = v / f

    st.divider()

    # 계산 결과 표시
    st.subheader("2. 물리량 계산 결과")

    col1, col2, col3 = st.columns(3)

    col1.metric("전단파 속력", f"{v:.3f} m/s")
    col2.metric("파장", f"{wavelength * 100:.2f} cm")
    col3.metric("주기", f"{1000 / f:.2f} ms")

    st.divider()

    # 파동 생성
    st.subheader("3. 전단파 전파 시각화")

    x = np.linspace(0, 0.2, 1000)
    amplitude = 1

    def make_wave(t):
        return amplitude * np.sin(
            2 * np.pi * (x / wavelength - f * t)
        )

    # 파동 애니메이션 프레임 생성
    times = np.linspace(0, 1 / f, 40, endpoint=False)

    frames = [
        go.Frame(
            data=[
                go.Scatter(
                    x=x * 100,
                    y=make_wave(t)
                )
            ],
            name=str(i)
        )
        for i, t in enumerate(times)
    ]

    fig = go.Figure(
        data=[
            go.Scatter(
                x=x * 100,
                y=make_wave(0),
                mode="lines",
                line=dict(color="#269DAB", width=3),
                name="전단파"
            )
        ],
        frames=frames
    )

    fig.update_layout(
        xaxis_title="위치 (cm)",
        yaxis_title="상대 변위",
        xaxis=dict(range=[0, 20]),
        yaxis=dict(range=[-1.5, 1.5]),
        height=450,
        template="plotly_white",
        updatemenus=[
            dict(
                type="buttons",
                direction="left",
                x=0,
                y=1.15,
                buttons=[
                    dict(
                        label="▶ 재생",
                        method="animate",
                        args=[
                            None,
                            {
                                "frame": {
                                    "duration": 70,
                                    "redraw": False
                                },
                                "transition": {"duration": 0},
                                "fromcurrent": True
                            }
                        ]
                    ),
                    dict(
                        label="Ⅱ 일시 정지",
                        method="animate",
                        args=[
                            [None],
                            {
                                "frame": {
                                    "duration": 0,
                                    "redraw": False
                                },
                                "mode": "immediate"
                            }
                        ]
                    )
                ]
            )
        ]
    )

    st.plotly_chart(fig, use_container_width=True)

    st.caption(
        "파동의 움직임을 관찰하기 위해 시간을 느리게 재생하고 "
        "변위의 크기를 상대적인 값으로 표시하였습니다."
    )

    st.divider()

    # 물리학적 계산 과정
    st.subheader("4. 물리학적 원리 및 계산 과정")

    st.markdown("**전단파의 전파 속력**")

    st.latex(r"v=\sqrt{\frac{G}{\rho}}")

    st.latex(
        rf"v=\sqrt{{\frac{{{G_pa:.0f}}}{{{rho}}}}}"
        rf"={v:.3f}\,\mathrm{{m/s}}"
    )

    st.markdown("**파동의 파장**")

    st.latex(r"\lambda=\frac{v}{f}")

    st.latex(
        rf"\lambda=\frac{{{v:.3f}}}{{{f}}}"
        rf"={wavelength:.4f}\,\mathrm{{m}}"
    )

    st.markdown("**전단 탄성률 역산**")

    estimated_G = rho * (f * wavelength) ** 2

    st.latex(r"G=\rho f^2\lambda^2")

    st.success(
        f"파동의 진동수와 파장을 이용하여 역산한 "
        f"전단 탄성률: {estimated_G / 1000:.3f} kPa"
    )

    st.divider()

    st.subheader("5. 탐구 결과 해석")

    st.markdown("""
    - 밀도가 일정할 때 전단 탄성률이 증가하면 전단파의
      전파 속력이 증가합니다.
    - 전단 탄성률이 일정할 때 밀도가 증가하면
      전파 속력이 감소합니다.
    - 동일한 매질에서 진동수가 증가하면 파장이 감소합니다.
    - 파동의 진동수와 파장을 측정하면 이상적인 탄성 매질의
      전단 탄성률을 추정할 수 있습니다.
    """)

    st.info(
        "본 시뮬레이션은 균질한 선형 탄성 매질을 가정합니다. "
        "실제 인체 조직의 점탄성, 파동 감쇠 및 반사 현상은 "
        "고려하지 않은 단순화된 물리학적 모형입니다."
    )
