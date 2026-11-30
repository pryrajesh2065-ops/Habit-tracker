"""DAYFLOW — Smart Daily Planner & Live Productivity Tracker.

Main Streamlit application entry point, custom sidebar navigation, and theme orchestration.
"""

from __future__ import annotations

from datetime import date
from pathlib import Path
from typing import Callable

import streamlit as st

from database.repository import DayflowRepository
from pages import (
    render_analytics,
    render_daily_planner,
    render_dashboard,
    render_focus_timer,
    render_goal_manager,
    render_habit_tracker,
    render_history,
    render_settings,
    render_task_manager,
)
from utilities.analytics_engine import get_dashboard_snapshot
from utilities.formatters import format_duration
from utilities.theme import inject_theme_css

LOGO_PATH = Path(__file__).resolve().parent / "assets" / "logo.svg"

st.set_page_config(
    page_title="DAYFLOW — Smart Daily Planner & Live Productivity Tracker",
    page_icon=str(LOGO_PATH) if LOGO_PATH.exists() else "✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

PageRenderer = Callable[[DayflowRepository, dict[str, str]], None]

NAV_SECTIONS: list[tuple[str, list[tuple[str, str, PageRenderer]]]] = [
    (
        "Workspace",
        [
            ("Dashboard", "🏠  Dashboard", render_dashboard),
            ("Daily Planner", "📅  Daily Planner", render_daily_planner),
            ("Task Manager", "🗂️  Task Manager", render_task_manager),
        ],
    ),
    (
        "Flow & Growth",
        [
            ("Habit Tracker", "🔥  Habit Tracker", render_habit_tracker),
            ("Goal Manager", "🎯  Goal Manager", render_goal_manager),
            ("Focus Timer", "⏱️  Focus Timer", render_focus_timer),
        ],
    ),
    (
        "Insights",
        [
            ("Analytics", "📊  Analytics", render_analytics),
            ("History", "📜  History", render_history),
            ("Settings", "⚙️  Settings", render_settings),
        ],
    ),
]


def _build_page_map() -> dict[str, PageRenderer]:
    mapping: dict[str, PageRenderer] = {}
    for _, items in NAV_SECTIONS:
        for key, _, renderer in items:
            mapping[key] = renderer
    return mapping


def _render_sidebar(repo: DayflowRepository, settings: dict[str, str]) -> str:
    """Render the custom SaaS sidebar navigation, live mini-pulse, and theme toggle."""
    theme_name = settings.get("theme", "light")
    focus_goal = int(settings.get("daily_focus_goal_minutes", "120") or 120)

    if "active_page" not in st.session_state:
        default_page = settings.get("default_page", "Dashboard")
        st.session_state["active_page"] = default_page if default_page in _build_page_map() else "Dashboard"

    logo_svg = LOGO_PATH.read_text(encoding="utf-8") if LOGO_PATH.exists() else ""
    logo_inline = (
        f'<div style="width:36px; height:36px; flex-shrink:0;">{logo_svg}</div>'
        if logo_svg
        else '<div style="font-size:1.5rem;">✦</div>'
    )

    with st.sidebar:
        st.markdown(
            f"""
            <div class="df-brand-card">
              {logo_inline}
              <div>
                <div class="df-brand-title">DAYFLOW</div>
                <div class="df-brand-sub">Smart Daily Planner</div>
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        for section_title, items in NAV_SECTIONS:
            st.markdown(
                f'<div class="df-sidebar-section-label">{section_title}</div>',
                unsafe_allow_html=True,
            )
            for page_key, label, _ in items:
                is_active = st.session_state["active_page"] == page_key
                if st.button(
                    label,
                    key=f"nav_{page_key}",
                    type="primary" if is_active else "secondary",
                    width="stretch",
                ):
                    st.session_state["active_page"] = page_key
                    st.rerun()

        # Live Today Snapshot in Sidebar
        snapshot = get_dashboard_snapshot(repo, target_date=date.today(), focus_goal_minutes=focus_goal)
        st.markdown(
            f"""
            <div class="df-sidebar-pill">
              <div style="font-size: 0.72rem; font-weight: 700; text-transform: uppercase;
                          letter-spacing: 0.08em; color: var(--accent-strong); margin-bottom: 8px;">
                Live Pulse · Today
              </div>
              <div class="df-sidebar-pill-row">
                <span>Productivity</span>
                <strong>{snapshot['productivity_pct']:.0f}%</strong>
              </div>
              <div class="df-sidebar-pill-row">
                <span>Tasks</span>
                <strong>{snapshot['completed_tasks']}/{snapshot['total_tasks']}</strong>
              </div>
              <div class="df-sidebar-pill-row" style="margin-bottom: 0;">
                <span>Focus</span>
                <strong>{format_duration(snapshot['focus_minutes'])}</strong>
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("<div style='height: 0.65rem'></div>", unsafe_allow_html=True)
        next_theme = "dark" if theme_name == "light" else "light"
        toggle_label = "🌙 Switch to Dark" if theme_name == "light" else "☀️ Switch to Light"
        if st.button(toggle_label, key="sidebar_theme_toggle", width="stretch"):
            repo.set_setting("theme", next_theme)
            st.rerun()

    return st.session_state["active_page"]


def main() -> None:
    """Initialize repository, theme, navigation, and render active page."""
    repo = DayflowRepository()
    settings = repo.get_all_settings()
    theme_name = settings.get("theme", "light")

    inject_theme_css(theme_name)
    active_page = _render_sidebar(repo, settings)

    page_map = _build_page_map()
    renderer = page_map.get(active_page, render_dashboard)
    renderer(repo, settings)


if __name__ == "__main__":
    main()
