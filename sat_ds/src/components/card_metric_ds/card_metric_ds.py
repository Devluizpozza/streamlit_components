import hashlib
from enum import Enum
from pathlib import Path
from typing import Literal
import streamlit as st
from theme.colors import (
    ACURACIA_HIGH,
    ACURACIA_HIGH_DELTA,
    ACURACIA_MEDIUM,
    ACURACIA_LOW,
)


class CategoryType(str, Enum):
    HIGH   = "high"
    MEDIUM = "medium"
    LOW    = "low"


_CATEGORY_BORDER_COLOR: dict[CategoryType, str] = {
    CategoryType.HIGH:   ACURACIA_HIGH,
    CategoryType.MEDIUM: ACURACIA_MEDIUM,
    CategoryType.LOW:    ACURACIA_LOW,
}


def _load_css() -> None:
    """Injects component CSS on every render (required for @st.fragment compatibility)."""
    css_path = Path(__file__).parent / "css" / f"{Path(__file__).stem}.css"
    st.markdown(
        f"<style>{css_path.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True,
    )


def card_metric_ds(
    title: str,
    value: str,
    icon: str = "",
    enabled_icon: bool = False,
    delta_visible: bool = False,
    delta: str = "",
    delta_color: str = ACURACIA_HIGH_DELTA,
    delta_bg_color: str = "",
    tooltip_icon: str = "ℹ️",
    tooltip: str = "",
    key: str = "",
    category_type: CategoryType | None = None,
    size: Literal["sm", "md", "lg"] = "sm",
    footer_visible: bool = False,
    footer_value: str = "",
) -> None:
    """
    Reusable Metric Card component — wrapper customizado de st.metric.

    Args:
        title:           Label do metric (topo do card).
        value:           Valor principal do metric.
        icon:            Emoji/ícone exibido à direita do valor (quando enabled_icon=True).
        enabled_icon:    Se True, exibe o ícone à direita do valor. Padrão: False.
        delta_visible:   Se True, exibe o delta. Padrão: False.
        delta:           Texto do delta (usado quando delta_visible=True).
        delta_color:     Cor do texto do delta. Padrão: "#4CAF50".
        delta_bg_color:  Cor de fundo do delta. Padrão: "" (sem background).
        tooltip_icon:    Não utilizado (st.metric usa seu próprio ícone de help). Mantido por compatibilidade.
        tooltip:         Texto do tooltip exibido ao passar o mouse no ícone de help do metric.
        key:             Chave única opcional. Obrigatório quando o mesmo título aparece mais de uma vez na página.
        category_type:   Nível de acurácia do card (CategoryType.HIGH/MEDIUM/LOW).
                         Define a cor da borda inferior: HIGH=#6A9B53, MEDIUM=#E8BD00, LOW=#D94A48.
        size:            Tamanho do card. "sm" = padrão; "md" = padding e valor maiores; "lg" = ainda maior.
        footer_visible:  Se True, exibe texto abaixo do value, dentro do card. Padrão: False.
        footer_value:    Texto exibido abaixo do value (quando footer_visible=True). Padrão: "".
    """
    _load_css()

    key_hash = key if key else hashlib.md5(title.encode()).hexdigest()[:8]
    container_key = f"card_metric_{key_hash}"
    s = f"st-key-{container_key}"

    overrides: list[str] = []

    if delta_visible:
        overrides.append(f"""
[class*="{s}"][class*="{s}"][class*="{s}"][class*="{s}"] [data-testid="stMetricDelta"],
[class*="{s}"][class*="{s}"][class*="{s}"][class*="{s}"] [data-testid="stMetricDelta"] * {{
    color: {delta_color} !important;
}}
""")
        if delta_bg_color:
            overrides.append(f"""
[class*="{s}"][class*="{s}"][class*="{s}"][class*="{s}"] [data-testid="stMetricDelta"] {{
    background-color: {delta_bg_color} !important;
    border-radius: 4px !important;
    padding: 2px 6px !important;
}}
""")

    if not enabled_icon:
        # Suprime qualquer ::after definido globalmente (ex: ícones SVG do GESSUPER.css)
        overrides.append(f"""
[class*="{s}"][class*="{s}"][class*="{s}"][class*="{s}"] [data-testid="stMetricValue"]::after {{
    content: none !important;
    display: none !important;
}}
""")
    elif icon:
        # Emoji ou caractere de texto
        overrides.append(f"""
[class*="{s}"][class*="{s}"][class*="{s}"][class*="{s}"] [data-testid="stMetricValue"]::after {{
    content: "{icon}";
    font-size: 1.4rem;
    opacity: 0.2;
    margin-left: 0.4rem;
    vertical-align: middle;
}}
""")

    if size == "md":
        overrides.append(f"""
[class*="{s}"] [data-testid="stMetric"] {{
    padding: 20px 16px !important;
}}
[class*="{s}"] [data-testid="stMetricValue"] {{
    font-size: 2rem !important;
}}
""")

    elif size == "lg":
        overrides.append(f"""
[class*="{s}"] [data-testid="stMetric"] {{
    padding: 28px 20px !important;
}}
[class*="{s}"] [data-testid="stMetricValue"] {{
    font-size: 2.6rem !important;
}}
""")

    if category_type is not None:
        border_color = _CATEGORY_BORDER_COLOR[CategoryType(category_type)]
        overrides.append(f"""
[class*="{s}"][class*="{s}"] [data-testid="stMetric"] {{
    border-bottom: 3px solid {border_color} !important;
}}
""")

    if not delta_visible:
        # Oculta visualmente mas mantém o espaço reservado — evita que o value
        # mude de posição entre cards com e sem delta visível
        overrides.append(f"""
[class*="{s}"] [data-testid="stMetricDelta"] {{
    visibility: hidden !important;
}}
""")

    if footer_visible and footer_value:
        # position:absolute remove o ::before do fluxo normal → não conflita com height:100% de N.
        _left  = {"sm": "19px", "md": "35px", "lg": "12px"}[size]
        _pb    = {"sm": "32px", "md": "36px",  "lg": "38px"}[size]
        escaped = footer_value.replace('"', '\\"').replace("'", "\\'")
        overrides.append(f"""
[class*="{s}"] [data-testid="stMetric"] {{
    position: relative !important;
    padding-bottom: {_pb} !important;
}}
[class*="{s}"][class*="{s}"][class*="{s}"][class*="{s}"] [data-testid="stMetric"]::before {{
    content: "{escaped}" !important;
    position: absolute !important;
    bottom: 3px !important;
    left: {_left} !important;
    color: #71717A !important;
    font-family: Roboto, sans-serif !important;
    font-size: 10px !important;
    font-style: normal !important;
    font-weight: 400 !important;
    line-height: normal !important;
    letter-spacing: 0.851px !important;
    text-transform: uppercase !important;
}}
""")

    # Sempre injeta o bloco <style> (mesmo vazio) para que todos os cards
    # tenham a mesma quantidade de elementos Streamlit e fiquem alinhados nas colunas
    st.markdown(
        f"<style>{''.join(overrides)}</style>",
        unsafe_allow_html=True,
    )

    with st.container(key=container_key):
        st.metric(
            label=title,
            value=value,
            delta=delta if delta_visible else "·",
            help=tooltip if tooltip else None,
        )
