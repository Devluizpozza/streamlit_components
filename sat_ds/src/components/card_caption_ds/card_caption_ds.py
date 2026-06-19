from pathlib import Path
import streamlit as st


def _load_css() -> None:
    css_path = Path(__file__).parent / "css" / "card_caption_ds.css"
    st.markdown(
        f"<style>{css_path.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True,
    )


def card_caption_ds(
    title: str,
    subtitle: str = "",
    icon: str = "",
    border: str = "",
    bg_color: str = "#fff",
    border_radius: str = "15px",
) -> None:
    """
    Card simples com ícone opcional à esquerda e título centralizado.

    Args:
        title: Texto em negrito (ex: "ALTA"). Centralizado vertical e horizontalmente.
        subtitle: Texto regular exibido após o título (ex: " - Consenso 3 IAs").
        icon: Emoji exibido à esquerda do título. Padrão: sem ícone.
        border: Valor CSS completo da borda (ex: "1px solid #333"). Padrão: sem borda.
        bg_color: Cor de fundo. Padrão: #fff.
        border_radius: Arredondamento dos cantos. Padrão: 15px.
    """
    _load_css()
    icon_html = f'<span class="card-caption-ds__icon">{icon}</span>' if icon else ""
    subtitle_html = f'<span class="card-caption-ds__subtitle">{subtitle}</span>' if subtitle else ""
    border_style = border if border else "none"
    st.markdown(
        f'<div class="card-caption-ds" style="border:{border_style};background:{bg_color};border-radius:{border_radius};">'
        f"{icon_html}"
        f'<span class="card-caption-ds__title">{title}</span>'
        f"{subtitle_html}"
        f"</div>",
        unsafe_allow_html=True,
    )
