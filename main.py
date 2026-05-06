import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# ─────────────────────────────────────────
# 가상 날씨 데이터
# ─────────────────────────────────────────
RAW_DATA = [
    {
        "date": "2026-05-06", "day": "화",
        "kma":  {"condition": "맑음",    "high": 22, "low": 11},
        "accu": {"condition": "맑음",    "high": 23, "low": 12},
        "goog": {"condition": "구름조금","high": 21, "low": 11},
        "humidity": 45, "wind": 14, "precip": 0,
    },
    {
        "date": "2026-05-07", "day": "수",
        "kma":  {"condition": "구름많음","high": 24, "low": 13},
        "accu": {"condition": "구름많음","high": 25, "low": 14},
        "goog": {"condition": "구름조금","high": 23, "low": 13},
        "humidity": 55, "wind": 12, "precip": 10,
    },
    {
        "date": "2026-05-08", "day": "목",
        "kma":  {"condition": "흐림","high": 20, "low": 14},
        "accu": {"condition": "비",  "high": 19, "low": 15},
        "goog": {"condition": "흐림","high": 20, "low": 13},
        "humidity": 75, "wind": 18, "precip": 40,
    },
    {
        "date": "2026-05-09", "day": "금",
        "kma":  {"condition": "비","high": 18, "low": 12},
        "accu": {"condition": "비","high": 18, "low": 11},
        "goog": {"condition": "비","high": 17, "low": 12},
        "humidity": 85, "wind": 22, "precip": 80,
    },
    {
        "date": "2026-05-10", "day": "토",
        "kma":  {"condition": "구름조금","high": 21, "low": 10},
        "accu": {"condition": "맑음",    "high": 22, "low": 10},
        "goog": {"condition": "구름많음","high": 20, "low": 11},
        "humidity": 50, "wind": 15, "precip": 10,
    },
    {
        "date": "2026-05-11", "day": "일",
        "kma":  {"condition": "맑음","high": 25, "low": 13},
        "accu": {"condition": "맑음","high": 26, "low": 14},
        "goog": {"condition": "맑음","high": 24, "low": 13},
        "humidity": 40, "wind": 10, "precip": 0,
    },
    {
        "date": "2026-05-12", "day": "월",
        "kma":  {"condition": "맑음",    "high": 27, "low": 15},
        "accu": {"condition": "구름조금","high": 26, "low": 16},
        "goog": {"condition": "맑음",    "high": 27, "low": 14},
        "humidity": 42, "wind": 8, "precip": 0,
    },
]

# 소스별 색상
COLOR_KMA  = "#0ea5e9"   # 하늘색 — 기상청
COLOR_ACCU = "#f59e0b"   # 앰버   — AccuWeather
COLOR_GOOG = "#10b981"   # 에메랄드 — Google Weather

CONDITION_EMOJI = {
    "맑음":    "☀️",
    "구름조금": "🌤️",
    "구름많음": "⛅",
    "흐림":    "☁️",
    "비":      "🌧️",
    "눈":      "❄️",
    "천둥":    "⛈️",
}


# ─────────────────────────────────────────
# 헬퍼 함수
# ─────────────────────────────────────────
def to_f(c: float) -> float:
    return round(c * 9 / 5 + 32, 1)


def fmt_temp(value: float, use_f: bool) -> str:
    if use_f:
        return f"{to_f(value)}°F"
    return f"{value}°C"


def build_label(row: dict) -> str:
    month = int(row["date"].split("-")[1])
    day   = int(row["date"].split("-")[2])
    return f"{month}/{day} ({row['day']})"


def condition_label(condition: str) -> str:
    emoji = CONDITION_EMOJI.get(condition, "🌡️")
    return f"{emoji} {condition}"


# ─────────────────────────────────────────
# Streamlit 앱
# ─────────────────────────────────────────
st.set_page_config(
    page_title="서울 날씨 비교",
    page_icon="🌤️",
    layout="wide",
)

# ── 사이드바 ────────────────────────────
with st.sidebar:
    st.markdown("## 📍 서울 날씨 비교")
    st.caption("Seoul Weather Comparison")
    st.divider()

    use_f = st.toggle("단위 변경: °F (Fahrenheit)", value=False)
    unit  = "°F" if use_f else "°C"

    st.divider()
    st.markdown("**소스 색상 범례**")
    st.markdown(
        f'<span style="color:{COLOR_KMA}">●</span> 기상청 (KMA)',
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<span style="color:{COLOR_ACCU}">●</span> AccuWeather',
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<span style="color:{COLOR_GOOG}">●</span> Google Weather',
        unsafe_allow_html=True,
    )

# ── 메인 타이틀 ─────────────────────────
st.title("🌤️ 서울 7일 날씨 예보 비교")
st.caption("기상청 · AccuWeather · Google Weather 가상 비교 데이터")

# ── 선 그래프 ───────────────────────────
labels = [build_label(r) for r in RAW_DATA]

fig = go.Figure()

def add_lines(source_key: str, label: str, color: str):
    highs = [
        to_f(r[source_key]["high"]) if use_f else r[source_key]["high"]
        for r in RAW_DATA
    ]
    lows = [
        to_f(r[source_key]["low"]) if use_f else r[source_key]["low"]
        for r in RAW_DATA
    ]
    fig.add_trace(go.Scatter(
        x=labels, y=highs,
        mode="lines+markers",
        name=f"{label} 최고",
        line=dict(color=color, width=2),
        marker=dict(size=6),
    ))
    fig.add_trace(go.Scatter(
        x=labels, y=lows,
        mode="lines+markers",
        name=f"{label} 최저",
        line=dict(color=color, width=2, dash="dot"),
        marker=dict(size=5),
    ))

add_lines("kma",  "기상청",       COLOR_KMA)
add_lines("accu", "AccuWeather", COLOR_ACCU)
add_lines("goog", "Google",      COLOR_GOOG)

fig.update_layout(
    title=f"온도 비교 ({unit})",
    xaxis_title="날짜",
    yaxis_title=f"온도 ({unit})",
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
    hovermode="x unified",
    height=420,
    margin=dict(l=40, r=20, t=60, b=40),
)
fig.update_xaxes(showgrid=True, gridcolor="#e2e8f0")
fig.update_yaxes(showgrid=True, gridcolor="#e2e8f0")

st.plotly_chart(fig, use_container_width=True)

# ── 상세 날씨 표 ────────────────────────
st.subheader("📋 일별 상세 날씨")

rows = []
for r in RAW_DATA:
    def t(val):
        return fmt_temp(val, use_f)

    rows.append({
        "날짜":             build_label(r),
        "날씨 상태":         condition_label(r["kma"]["condition"]),
        f"기상청 ({unit})":  f"{t(r['kma']['high'])} / {t(r['kma']['low'])}",
        f"AccuWeather ({unit})": f"{t(r['accu']['high'])} / {t(r['accu']['low'])}",
        f"Google ({unit})": f"{t(r['goog']['high'])} / {t(r['goog']['low'])}",
        "습도 (%)":          f"{r['humidity']}%",
        "풍속 (km/h)":       f"{r['wind']} km/h",
        "강수 확률 (%)":      f"{r['precip']}%",
    })

df = pd.DataFrame(rows)
st.dataframe(df, use_container_width=True, hide_index=True)
