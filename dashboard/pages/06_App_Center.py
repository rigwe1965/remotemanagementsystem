"""App Center — Installed software inventory across all devices."""
import streamlit as st

from utils.auth import require_auth
from utils.nav import render_sidebar
from utils.ai_assistant import render_ai_assistant
from utils.styles import inject_css, badge, BRAND, stat_card
from utils.formatters import fmt_datetime, fmt_bytes
from utils.sanitize import esc

st.set_page_config(page_title="App Center — RMM", layout="wide")
inject_css()

client = require_auth()
render_sidebar()

st.markdown('<h1 style="margin:0">App Center</h1><p style="color:#4E5B72;margin:2px 0 1rem;font-size:0.88rem">Installed software across all devices</p>', unsafe_allow_html=True)

# ── Load devices ──────────────────────────────────────────────────────────────
with st.spinner("Loading devices..."):
    data, err = client.list_devices(per_page=200)
if err:
    st.warning(f"Could not load devices — {err}")
    st.stop()

devices = data.get("items", [])

if not devices:
    st.markdown('<div style="text-align:center;padding:3rem;background:#FFFFFF;border-radius:12px;border:1px solid #D7DBE2;color:#4E5B72"><div style="font-size:2rem;margin-bottom:0.75rem"><i class="fa-solid fa-box" style="color:#4E5B72"></i></div><div style="font-size:1rem;font-weight:600;color:#0F1B2D;margin-bottom:0.4rem">No devices registered</div><div style="font-size:0.85rem">Deploy the agent to register endpoints.</div></div>', unsafe_allow_html=True)
    st.stop()

# ── Toolbar ───────────────────────────────────────────────────────────────────
device_map = {d["hostname"]: d for d in devices}
device_names = list(device_map.keys())

col_sel, col_search, col_stat = st.columns([2, 2, 1])
with col_sel:
    chosen_hostname = st.selectbox("Select Device", device_names)
with col_search:
    search_q = st.text_input("Search software", placeholder="Filter by name or publisher...")

selected_device = device_map.get(chosen_hostname)

# ── Load software ─────────────────────────────────────────────────────────────
if selected_device:
    sw_data, sw_err = client.get_device_software(selected_device["id"], q=search_q or "")

    if sw_err:
        st.warning(f"Could not load software list: {sw_err}")
        sw_list = []
    else:
        sw_list = sw_data if isinstance(sw_data, list) else []

    # Client-side filter fallback
    if search_q and sw_list:
        q_lower = search_q.lower()
        sw_list = [
            s for s in sw_list
            if q_lower in (s.get("name") or "").lower()
            or q_lower in (s.get("publisher") or "").lower()
        ]

    with col_stat:
        st.metric("Installed Packages", len(sw_list))

    # ── Empty state ───────────────────────────────────────────────────────────
    if not sw_list:
        st.markdown(
            '<div style="text-align:center;padding:2.5rem;background:#FFFFFF;border-radius:12px;'
            'border:1px solid #D7DBE2;color:#4E5B72;margin-top:0.75rem">'
            '<div style="font-size:2rem;margin-bottom:0.5rem"><i class="fa-solid fa-magnifying-glass" style="color:#4E5B72"></i></div>'
            '<div style="font-size:0.95rem;font-weight:600;color:#0F1B2D;margin-bottom:0.3rem">No software found</div>'
            '<div style="font-size:0.82rem">Try a different search term or select another device.</div>'
            '</div>',
            unsafe_allow_html=True
        )
    else:
        # ── Table header ──────────────────────────────────────────────────────
        st.markdown(
            '<div style="display:grid;grid-template-columns:2.5fr 1.2fr 1.8fr 1fr 1.2fr;gap:8px;'
            'padding:0.45rem 1rem;background:#F3F4F6;border-radius:8px 8px 0 0;'
            'border:1px solid #D7DBE2;border-bottom:none;'
            'font-size:0.72rem;font-weight:700;color:#4E5B72">'
            '<div>Name</div><div>Version</div><div>Publisher</div><div>Source</div><div>Last Seen</div></div>',
            unsafe_allow_html=True
        )

        SOURCE_COLORS = {
            "winget":      BRAND["primary"],
            "choco":       "#F59E0B",
            "chocolatey":  "#F59E0B",
            "msi":         "#3B82F6",
            "registry":    "#8B5CF6",
            "manual":      BRAND["muted"],
        }

        # ── Table rows ────────────────────────────────────────────────────────
        rows_html = '<div style="border:1px solid #D7DBE2;border-radius:0 0 8px 8px;overflow:hidden">'
        for i, sw in enumerate(sw_list):
            bg = "#FFFFFF" if i % 2 == 0 else "#F7F8FA"
            src_raw = sw.get("source") or "unknown"
            src_color = SOURCE_COLORS.get(src_raw.lower(), BRAND["muted"])
            src_badge = badge(src_raw, src_color)
            last_seen = fmt_datetime(sw.get("last_seen") or "")
            name = esc(sw.get("name")) or "—"
            version = esc(sw.get("version")) or "—"
            publisher = esc(sw.get("publisher")) or "—"
            rows_html += (
                f'<div style="display:grid;grid-template-columns:2.5fr 1.2fr 1.8fr 1fr 1.2fr;gap:8px;'
                f'padding:0.5rem 1rem;background:{bg};border-bottom:1px solid #ECEEF2;'
                f'font-size:0.83rem;align-items:center">'
                f'<div style="font-weight:500;color:#0F1B2D;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{name}</div>'
                f'<div style="color:#4E5B72;font-family:monospace;font-size:0.79rem">{version}</div>'
                f'<div style="color:#3A475C;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{publisher}</div>'
                f'<div>{src_badge}</div>'
                f'<div style="color:#4E5B72;font-size:0.78rem">{last_seen}</div>'
                f'</div>'
            )
        rows_html += '</div>'
        st.markdown(rows_html, unsafe_allow_html=True)

        st.markdown(
            f'<div style="font-size:0.78rem;color:#4E5B72;margin-top:0.5rem;padding:0 0.25rem">'
            f'Showing {len(sw_list)} package{"s" if len(sw_list) != 1 else ""} on <b>{esc(chosen_hostname)}</b>'
            f'</div>',
            unsafe_allow_html=True
        )

render_ai_assistant("App Center", {"context": "navigation_only"})
