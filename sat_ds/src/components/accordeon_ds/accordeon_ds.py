from contextlib import contextmanager
from pathlib import Path
import streamlit as st


def _load_css() -> None:
    """Injects component CSS on every render (required for @st.fragment compatibility)."""
    css_path = Path(__file__).parent / "css" / f"{Path(__file__).stem}.css"
    st.markdown(
        f"<style>{css_path.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True,
    )


@contextmanager
def accordeon(label: str, expanded: bool = False, key: str = "", icon_color: str = ""):
    """
    Reusable Accordeon component.

    Args:
        label:      Título do expander (suporta ícones Material, ex: `:material/bar_chart: Título`).
        expanded:   Se o expander deve iniciar aberto. Padrão: False.
        key:        Chave única opcional. Necessário para usar icon_color.
        icon_color: Cor do ícone Material no header (ex: "#6A9B53"). Requer key.
    """
    _load_css()
    if key and icon_color:
        st.markdown(
            f"<style>[class*=\"st-key-{key}\"] summary svg {{ fill: {icon_color} !important; color: {icon_color} !important; }}</style>",
            unsafe_allow_html=True,
        )
    with st.expander(label, expanded=expanded, **{"key": key} if key else {}):
        yield
