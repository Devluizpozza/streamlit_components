from pathlib import Path
import streamlit as st


def _load_css() -> None:
    css_path = Path(__file__).parent / "css" / "fieldset_legend_ds.css"
    st.markdown(
        f"<style>{css_path.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True,
    )


def fieldset_legend_ds(legend: str, fields: list[dict], margin_bottom: str = "12px") -> None:
    """
    Card com borda fieldset, legend e campos subtitle/value dinâmicos.

    Args:
        legend:        Texto do label sobreposto à borda (ex: "Empresa").
        fields:        Lista de dicts com "label" e "value". De 1 a 4 itens.
        margin_bottom: Espaçamento abaixo do card. Padrão: "12px".
    """
    _load_css()

    n = len(fields)
    fields_html = "".join(
        f'<div class="dialog-card-field">'
        f'<span class="dialog-field-label">{f["label"]}</span>'
        f'<span class="dialog-field-value">{f["value"]}</span>'
        f'</div>'
        for f in fields
    )

    st.markdown(
        f'<fieldset class="dialog-card" style="margin-bottom:{margin_bottom};">'
        f'<legend class="dialog-card-legend">{legend}</legend>'
        f'<div class="dialog-card-row" data-fields="{n}">'
        f'{fields_html}'
        f'</div>'
        f'</fieldset>',
        unsafe_allow_html=True,
    )
