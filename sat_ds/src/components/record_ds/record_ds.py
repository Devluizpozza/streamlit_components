from pathlib import Path
import streamlit as st


def _load_css() -> None:
    """Injects component CSS on every render (required for @st.fragment compatibility)."""
    css_path = Path(__file__).parent / "css" / f"{Path(__file__).stem}.css"
    st.markdown(
        f"<style>{css_path.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True,
    )


def record_ds(
    razao_social: str,
    cnpj: str = "",
    ie: str = "",
    gerfe: str = "",
    icon_visible: bool = False,
    icon: str = "storefront",
) -> None:
    """
    Reusable Record DS component — ficha de identificação do contribuinte.

    Args:
        razao_social:  Nome/razão social exibido no cabeçalho da ficha.
        cnpj:          CNPJ do contribuinte.
        ie:            Inscrição Estadual do contribuinte.
        gerfe:         Nome do GERFE do contribuinte.
        icon_visible:  Se True, exibe o ícone Material Symbols antes da razão social. Padrão: False.
        icon:          Nome do ícone Material Symbols exibido quando icon_visible=True. Padrão: "storefront".
    """
    _load_css()

    icon_html = (
        f"<span class='record-ds-icon'>{icon}</span>"
        if icon_visible
        else ""
    )

    fields = [
        ("CNPJ", cnpj),
        ("IE", ie),
        ("GERFE", gerfe),
    ]
    filled = [(lbl, val) for lbl, val in fields if val]
    divider = "<div style='width:1px;background:#DDDDDD;align-self:stretch;margin:4px 16px;'></div>"
    parts = []
    for i, (lbl, val) in enumerate(filled):
        if i > 0:
            parts.append(divider)
        parts.append(
            f"<div style='margin-right:0;'>"
            f"<p class='record-ds-field-label'>{lbl}</p>"
            f"<p class='record-ds-field-value'>{val}</p>"
            f"</div>"
        )
    fields_html = "".join(parts)

    st.markdown(
        f"<div style='background:#ffffff;padding:12px 18px;border-radius:8px;border:1px solid #DDDDDD;border-top:3px solid var(--Components-Panel-card-border-color,#DDD);margin-bottom:1rem;'>"
        f"<p class='record-ds-title'>{icon_html}{razao_social}</p>"
        f"<div style='height:0;border-top:1px solid #DDDDDD;margin:8px -18px;'></div>"
        f"<div style='display:flex;flex-wrap:wrap;'>{fields_html}</div>"
        f"</div>",
        unsafe_allow_html=True,
    )
