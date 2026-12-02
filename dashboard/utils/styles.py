"""Centralized CSS and reusable HTML components for RMM Dashboard."""
import hashlib
import pathlib
import streamlit as st

from utils.sanitize import esc

_STATIC_DIR = pathlib.Path(__file__).parent.parent / "static"
_ASSETS_DIR = pathlib.Path(__file__).parent.parent / "assets"
# Font Awesome 6.5.1 (Free: icons CC BY 4.0, fonts OFL, code MIT) and the Schibsted Grotesk font (OFL) are served by the dashboard
# itself from static/, not from a CDN, so no visitor data goes to a third party. Same CSS file as the CDN copy, byte for byte.
_FA_LINK = '<link rel="stylesheet" href="/app/static/fontawesome/css/all.min.css"/>'


def _ensure_static_assets() -> None:
    """Copy assets/ (fonts, Font Awesome) into static/. In the demo static/ is an empty tmpfs at start, so copy what is missing."""
    import shutil
    for src in _ASSETS_DIR.rglob("*"):
        if src.is_file():
            dst = _STATIC_DIR / src.relative_to(_ASSETS_DIR)
            if not dst.exists():
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dst)


def _write_css(filename: str, css: str) -> str:
    """Write CSS to dashboard/static/<filename>, return cache-busted href."""
    _STATIC_DIR.mkdir(exist_ok=True)
    _ensure_static_assets()
    (_STATIC_DIR / filename).write_text(css, encoding="utf-8")
    v = hashlib.md5(css.encode()).hexdigest()[:8]
    return f"/app/static/{filename}?v={v}"

# ── Color tokens ──────────────────────────────────────────────────────────────
BRAND = {
    "primary":       "#0F766E",
    "primary_dark":  "#0B5A54",
    "primary_light": "#2DB3A6",
    "sidebar_bg":    "#0F1B2D",
    "bg":            "#F3F4F6",
    "card":          "#FFFFFF",
    "border":        "#D7DBE2",
    "text":          "#0F1B2D",
    "muted":         "#4E5B72",
    "success":       "#22C55E",
    "warning":       "#F59E0B",
    "danger":        "#EF4444",
    "info":          "#3B82F6",
    "offline":       "#8492A6",
}

STATUS_COLORS = {
    "healthy":  "#22C55E",
    "warning":  "#F59E0B",
    "critical": "#EF4444",
    "offline":  "#8492A6",
    "online":   "#22C55E",
    "unknown":  "#8492A6",
}

SEVERITY_COLORS = {
    "info":     "#3B82F6",
    "warning":  "#F59E0B",
    "critical": "#EF4444",
}

PRIORITY_COLORS = {
    "low":      "#8492A6",
    "medium":   "#3B82F6",
    "high":     "#F59E0B",
    "critical": "#EF4444",
}

# ── Global CSS rules (plain text — no <style> wrapper) ───────────────────────
_GLOBAL_CSS_RULES = """
@font-face { font-family: "Schibsted Grotesk"; src: url("/app/static/fonts/SchibstedGrotesk-latin-wght.woff2") format("woff2"); font-weight: 400 900; font-display: swap; }
/* Small buttons keep room for their label: the open-ticket arrow stays visible in its narrow column. */
[data-testid="stBaseButton-primary"], [data-testid="stBaseButton-secondary"] { min-width: 2.5rem; white-space: nowrap; }
#MainMenu,
footer,
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"],
button[data-testid="manage-app-button"],
[data-testid="collapsedControl"] {
    display: none !important;
}
header[data-testid="stHeader"] {
    background: transparent;
    height: 0 !important;
}
.appview-container > section:first-child { padding-top: 0; }
.main .block-container {
    padding-top: 1.75rem;
    padding-bottom: 2rem;
    padding-left: 2.25rem;
    padding-right: 2.25rem;
    max-width: 1600px;
}
[data-testid="stSidebar"] {
    background: #0F1B2D !important;
    border-right: 1px solid #26324B !important;
}
[data-testid="stSidebar"] > div {
    background: transparent !important;
    overflow-y: auto !important;
    max-height: 100vh !important;
}
[data-testid="stSidebar"] section { background: transparent !important; }
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] li,
[data-testid="stSidebar"] a,
[data-testid="stSidebar"] label {
    color: #C9D2E1 !important;
}
[data-testid="stSidebarNav"],
[data-testid="stSidebarNavItems"],
section[data-testid="stSidebar"] > div > div > div > ul,
nav[data-testid="stSidebarNav"] { display: none !important; }
[data-testid="stSidebarNavLink"] {
    border-radius: 6px;
    margin: 1px 6px;
    padding: 0.4rem 0.75rem;
    transition: background 0.15s ease;
}
[data-testid="stSidebarNavLink"]:hover {
    background: rgba(15,118,110,0.22) !important;
}
[data-testid="stSidebarNavLink"]:hover p,
[data-testid="stSidebarNavLink"]:hover span,
[data-testid="stSidebarNavLink"]:hover div {
    color: #FFFFFF !important;
}
[data-testid="stSidebarNavLink"][aria-selected="true"] {
    background: rgba(15,118,110,0.32) !important;
    border-left: 3px solid #2DB3A6 !important;
}
[data-testid="stSidebarNavLink"][aria-selected="true"] p,
[data-testid="stSidebarNavLink"][aria-selected="true"] span,
[data-testid="stSidebarNavLink"][aria-selected="true"] div {
    color: #FFFFFF !important;
}
.stButton > button,
[data-testid="stFormSubmitButton"] > button {
    background: #0F766E !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 7px;
    padding: 0.45rem 1.1rem;
    font-weight: 600;
    font-size: 0.875rem;
    transition: background 0.15s, transform 0.1s, box-shadow 0.15s;
    box-shadow: 0 1px 3px rgba(15,118,110,0.25);
}
.stButton > button:hover,
[data-testid="stFormSubmitButton"] > button:hover {
    background: #0F766E !important;
    color: #FFFFFF !important;
    transform: translateY(-1px);
    box-shadow: 0 4px 10px rgba(15,118,110,0.3);
}
.stButton > button:active,
[data-testid="stFormSubmitButton"] > button:active { transform: translateY(0); }
[data-testid="stSidebar"] .stButton > button {
    background: transparent;
    border: 1px solid #1A2740;
    color: #7F8BA3;
    box-shadow: none;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: rgba(15,118,110,0.18);
    color: #CCEBE7;
    border-color: #0B5A54;
}
.stTextInput > div > div > input {
    border-radius: 7px;
    border: 1.5px solid #D7DBE2;
    padding: 0.5rem 0.75rem;
    font-size: 0.9rem;
    transition: border-color 0.15s, box-shadow 0.15s;
}
.stTextInput > div > div > input:focus {
    border-color: #0F766E;
    box-shadow: 0 0 0 3px rgba(15,118,110,0.12);
}
.stSelectbox > div > div,
.stMultiSelect > div > div {
    border-radius: 7px;
    border-color: #D7DBE2;
}
[data-testid="stMetric"] {
    background: #FFFFFF;
    border-radius: 10px;
    padding: 1rem 1.25rem 0.9rem;
    border: 1px solid #D7DBE2;
    box-shadow: 0 1px 4px rgba(0,0,0,0.05);
}
[data-testid="stMetricValue"] {
    font-size: 1.9rem !important;
    font-weight: 700 !important;
    color: #0F1B2D !important;
    line-height: 1.15 !important;
}
[data-testid="stMetricLabel"] {
    font-size: 0.72rem !important;
    
    color: #4E5B72 !important;
    font-weight: 600 !important;
}
[data-testid="stMetricDelta"] { font-size: 0.78rem !important; }
[data-testid="stExpander"] {
    border: 1px solid #D7DBE2 !important;
    border-radius: 9px !important;
    overflow: hidden !important;
    margin-bottom: 0.5rem !important;
    box-shadow: 0 1px 3px rgba(0,0,0,0.04) !important;
}
[data-testid="stExpander"] > details > summary {
    background: #F7F8FA !important;
    padding: 0.7rem 1rem !important;
}
[data-testid="stExpander"] > details > summary:hover { background: #EEF6F5 !important; }
[data-testid="stExpander"] > details[open] > summary { border-bottom: 1px solid #D7DBE2 !important; }
[data-testid="stTabs"] button[role="tab"] {
    border-radius: 7px 7px 0 0;
    font-weight: 500;
    color: #4E5B72;
}
[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {
    color: #0F766E;
    border-bottom: 2px solid #0F766E;
}
[data-testid="stDataFrame"] {
    border-radius: 9px !important;
    overflow: hidden !important;
    border: 1px solid #D7DBE2 !important;
}
hr { border-color: #D7DBE2; margin: 1.2rem 0; }
h1 { font-size: 1.55rem !important; font-weight: 700 !important; color: #0F1B2D !important; }
h2 { font-size: 1.15rem !important; font-weight: 600 !important; color: #0F1B2D !important; }
h3 { font-size: 1rem !important; font-weight: 600 !important; color: #26324B !important; }
.stCaption, [data-testid="stCaptionContainer"] {
    color: #4E5B72 !important;
    font-size: 0.8rem !important;
}

/* ── Tablet (≤1024px) ────────────────────────────────────────────────────── */
@media (max-width: 1024px) {
    .main .block-container {
        padding-left: 1.25rem !important;
        padding-right: 1.25rem !important;
        padding-top: 1.25rem !important;
    }
    [data-testid="stMetricValue"] {
        font-size: 1.6rem !important;
    }
}

/* ── Mobile (≤768px) ─────────────────────────────────────────────────────── */
@media (max-width: 768px) {
    /* Reduce content padding */
    .main .block-container {
        padding-top: 0.75rem !important;
        padding-left: 0.6rem !important;
        padding-right: 0.6rem !important;
        padding-bottom: 1.5rem !important;
    }
    /* Stack all st.columns vertically */
    [data-testid="stHorizontalBlock"] {
        flex-wrap: wrap !important;
        gap: 0.4rem !important;
    }
    [data-testid="column"] {
        width: 100% !important;
        min-width: 100% !important;
        flex: 1 1 100% !important;
    }
    /* Metric cards */
    [data-testid="stMetric"] {
        padding: 0.65rem 0.9rem 0.6rem !important;
    }
    [data-testid="stMetricValue"] {
        font-size: 1.4rem !important;
    }
    [data-testid="stMetricLabel"] {
        font-size: 0.65rem !important;
    }
    /* Header sizes */
    h1 { font-size: 1.2rem !important; }
    h2 { font-size: 1rem !important; }
    h3 { font-size: 0.9rem !important; }
    /* Bigger tap targets for buttons (44px min per WCAG) */
    .stButton > button {
        min-height: 44px !important;
        font-size: 0.9rem !important;
        padding: 0.55rem 0.9rem !important;
    }
    /* Bigger inputs for touch */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        font-size: 1rem !important;
        min-height: 44px !important;
    }
    .stSelectbox > div > div,
    .stMultiSelect > div > div {
        min-height: 44px !important;
    }
    /* Tabs: horizontal scroll instead of wrap */
    [data-testid="stTabs"] {
        overflow-x: auto !important;
        -webkit-overflow-scrolling: touch !important;
    }
    [data-testid="stTabs"] [role="tablist"] {
        flex-wrap: nowrap !important;
        white-space: nowrap !important;
    }
    /* Expanders */
    [data-testid="stExpander"] > details > summary {
        padding: 0.75rem 0.85rem !important;
        font-size: 0.9rem !important;
    }
    /* DataFrame horizontal scroll */
    [data-testid="stDataFrame"] {
        overflow-x: auto !important;
        -webkit-overflow-scrolling: touch !important;
    }
    /* Sidebar: constrain width so it doesn't push content off-screen */
    [data-testid="stSidebar"] {
        min-width: 230px !important;
        max-width: 82vw !important;
    }
    /* Login card full-width */
    .login-card {
        border-radius: 10px !important;
        padding: 1.5rem 1.1rem 1.25rem !important;
    }
}

/* ── Very small (≤480px) ─────────────────────────────────────────────────── */
@media (max-width: 480px) {
    .main .block-container {
        padding-left: 0.4rem !important;
        padding-right: 0.4rem !important;
    }
    [data-testid="stMetricValue"] {
        font-size: 1.25rem !important;
    }
    h1 { font-size: 1.05rem !important; }
}
"""

_LOGIN_CSS_RULES = """.main .block-container {
    padding-top: 0 !important;
    max-width: 100% !important;
    padding-left: 0 !important;
    padding-right: 0 !important;
}"""


def _hex_to_rgb(hex_color: str):
    h = hex_color.lstrip('#')
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def inject_css():
    """Apply global brand CSS via static file (Streamlit 1.36+ compatible)."""
    css = _GLOBAL_CSS_RULES
    branding = st.session_state.get("_branding", {})
    primary = (branding.get("primary_color") or "#0F766E").strip()
    if primary and primary != "#0F766E":
        r, g, b = _hex_to_rgb(primary)
        css = (css
               .replace("#0F766E", primary)
               .replace("rgba(15,118,110,", f"rgba({r},{g},{b},"))
    href = _write_css("brand.css", css)
    st.markdown(
        f'{_FA_LINK}\n<link rel="stylesheet" href="{href}">',
        unsafe_allow_html=True,
    )


def inject_login_css():
    """Additional CSS for the login page."""
    href = _write_css("login_extra.css", _LOGIN_CSS_RULES)
    st.markdown(f'<link rel="stylesheet" href="{href}">', unsafe_allow_html=True)


# ── HTML component helpers ────────────────────────────────────────────────────

def stat_card(title: str, value, subtitle: str = "", accent: str = "#0F766E", icon: str = "", trend: str = "") -> str:
    """Styled stat card — single-line HTML (no newlines) to avoid Streamlit Markdown parser issues."""
    t_color = "#22C55E" if str(trend).startswith("+") else "#EF4444" if str(trend).startswith("-") else "#4E5B72"
    trend_html = f'<span style="color:{t_color};font-size:0.78rem;font-weight:600">{trend}</span>' if trend else ""
    sub_html = f'<div style="font-size:0.78rem;color:#4E5B72;margin-top:4px">{subtitle}</div>' if subtitle else ""
    icon_html = f'<span style="font-size:1.4rem;opacity:0.8;line-height:1">{icon}</span>' if icon else ""
    return (
        f'<div style="background:#FFFFFF;border-radius:12px;padding:1.2rem 1.4rem 1rem;'
        f'border:1px solid #D7DBE2;box-shadow:0 2px 8px rgba(0,0,0,0.05);border-top:3px solid {accent}">'
        f'<div style="display:flex;justify-content:space-between;align-items:flex-start;margin-bottom:0.5rem">'
        f'<span style="font-size:0.7rem;font-weight:700;color:#4E5B72">{title}</span>'
        f'{icon_html}</div>'
        f'<div style="display:flex;align-items:baseline;gap:8px">'
        f'<span style="font-size:2rem;font-weight:700;color:#0F1B2D;line-height:1">{value}</span>'
        f'{trend_html}</div>'
        f'{sub_html}</div>'
    )


def badge(text: str, color: str) -> str:
    return (
        f'<span style="background:{color}1A;color:{color};padding:3px 10px;'
        f'border-radius:20px;font-size:0.72rem;font-weight:700;'
        f'border:1px solid {color}33;white-space:nowrap">{text.upper()}</span>'
    )


def section_header(title: str, subtitle: str = "") -> str:
    sub = f'<span style="display:block;font-size:0.82rem;color:#4E5B72;margin-top:1px">{subtitle}</span>' if subtitle else ""
    return f'<div style="margin-bottom:0.75rem"><span style="font-size:1rem;font-weight:700;color:#0F1B2D">{title}</span>{sub}</div>'


def device_mini_card(device: dict) -> str:
    """Compact device card — single-line HTML."""
    status = device.get("status", "unknown")
    color = STATUS_COLORS.get(status, "#8492A6")
    dot = "#22C55E" if device.get("is_online", False) else "#8492A6"
    metrics = device.get("latest_metrics") or {}
    cpu  = metrics.get("cpu_pct",  0) or 0
    ram  = metrics.get("ram_pct",  0) or 0
    disk = metrics.get("disk_pct", 0) or 0

    def bar(pct):
        c = "#22C55E" if pct < 75 else ("#F59E0B" if pct < 90 else "#EF4444")
        return f'<div style="background:#ECEEF2;border-radius:3px;height:4px"><div style="background:{c};width:{min(pct,100):.0f}%;height:4px;border-radius:3px"></div></div>'

    return (
        f'<div style="background:#FFF;border-radius:10px;padding:0.85rem 1rem;'
        f'border:1px solid #D7DBE2;box-shadow:0 1px 4px rgba(0,0,0,0.04);margin-bottom:0.4rem">'
        f'<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px">'
        f'<div style="display:flex;align-items:center;gap:7px">'
        f'<div style="width:7px;height:7px;border-radius:50%;background:{dot};box-shadow:0 0 5px {dot}88;flex-shrink:0"></div>'
        f'<span style="font-weight:600;color:#0F1B2D;font-size:0.83rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:120px">{esc(device.get("hostname","—")) or "—"}</span>'
        f'</div>'
        f'<span style="background:{color}15;color:{color};padding:2px 7px;border-radius:20px;font-size:0.65rem;font-weight:700">{status.upper()}</span>'
        f'</div>'
        f'<div style="color:#4E5B72;font-size:0.72rem;margin-bottom:8px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{esc(device.get("ip_address","—")) or "—"}</div>'
        f'<div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:5px;font-size:0.7rem;color:#4E5B72">'
        f'<div>CPU {cpu:.0f}%{bar(cpu)}</div>'
        f'<div>RAM {ram:.0f}%{bar(ram)}</div>'
        f'<div>DSK {disk:.0f}%{bar(disk)}</div>'
        f'</div></div>'
    )


def alert_row(alert: dict) -> str:
    """Alert row — single-line HTML."""
    from utils.formatters import fmt_datetime
    sev = alert.get("severity", "info")
    color = SEVERITY_COLORS.get(sev, "#8492A6")
    status = alert.get("status", "")
    s_color = "#22C55E" if status == "resolved" else "#EF4444"
    hostname = alert.get("device_hostname", "")
    host_part = f' · <b style="color:#0F1B2D">{esc(hostname)}</b>' if hostname else ""
    ts = fmt_datetime(alert.get("triggered_at", ""))
    msg = esc(alert.get("message", "—")) or "—"
    return (
        f'<div style="display:flex;align-items:flex-start;gap:10px;padding:0.65rem 0.85rem;'
        f'border-radius:8px;margin-bottom:0.35rem;background:#F7F8FA;border:1px solid #E4E7EC">'
        f'<div style="width:3px;min-height:36px;border-radius:3px;background:{color};flex-shrink:0;margin-top:2px"></div>'
        f'<div style="flex:1;min-width:0">'
        f'<div style="font-size:0.84rem;font-weight:500;color:#0F1B2D;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{msg}</div>'
        f'<div style="font-size:0.73rem;color:#4E5B72;margin-top:2px">{ts}{host_part} · <span style="color:{s_color};font-weight:600">{status.upper()}</span></div>'
        f'</div>'
        f'<span style="background:{color}15;color:{color};padding:2px 8px;border-radius:20px;font-size:0.68rem;font-weight:700;white-space:nowrap;flex-shrink:0">{sev.upper()}</span>'
        f'</div>'
    )


def activity_row(item: dict) -> str:
    """Activity row — single-line HTML."""
    from utils.formatters import fmt_datetime
    action = item.get("action", "")
    resource = item.get("resource_type", "")
    ip = item.get("ip_address", "")
    color = {"CREATE": "#22C55E", "UPDATE": "#3B82F6", "DELETE": "#EF4444", "LOGIN": "#8B5CF6"}.get(action.upper(), "#4E5B72")
    ts = fmt_datetime(item.get("created_at", ""))
    suffix = f" · {esc(ip)}" if ip else ""
    return (
        f'<div style="display:flex;align-items:center;gap:10px;padding:0.55rem 0;border-bottom:1px solid #ECEEF2">'
        f'<span style="background:{color}15;color:{color};padding:2px 8px;border-radius:5px;font-size:0.7rem;font-weight:700;min-width:56px;text-align:center;flex-shrink:0">{esc(action)}</span>'
        f'<span style="flex:1;font-size:0.83rem;color:#0F1B2D;font-weight:500;min-width:0">{esc(resource)}</span>'
        f'<span style="font-size:0.72rem;color:#4E5B72;white-space:nowrap;flex-shrink:0">{ts}{suffix}</span>'
        f'</div>'
    )


def plotly_layout(fig, height: int = 300, bg: str = "#FFFFFF"):
    """Apply consistent brand styling to a Plotly figure."""
    fig.update_layout(
        height=height,
        margin=dict(t=16, b=16, l=16, r=16),
        paper_bgcolor=bg,
        plot_bgcolor=bg,
        font=dict(family="sans-serif", color="#0F1B2D", size=12),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            font=dict(size=11),
        ),
        xaxis=dict(gridcolor="#ECEEF2", linecolor="#D7DBE2"),
        yaxis=dict(gridcolor="#ECEEF2", linecolor="#D7DBE2"),
    )
    return fig
