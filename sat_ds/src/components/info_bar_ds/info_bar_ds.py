import html as html_lib
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components
from theme.colors import INFO_BG, INFO_BORDER


def _load_css() -> None:
    """Injects component CSS on every render (required for @st.fragment compatibility)."""
    css_path = Path(__file__).parent / "css" / f"{Path(__file__).stem}.css"
    st.markdown(
        f"<style>{css_path.read_text(encoding='utf-8')}</style>",
        unsafe_allow_html=True,
    )


def info_bar_ds(
    text: str,
    bg_color: str = INFO_BG,
    border: str = f"1.5px solid {INFO_BORDER}",
    border_radius: str = "4px",
    text_color: str = "",
    margin_bottom: str = "",
    icon_title: str = "folder_copy",
    icon_visible: bool = False,
    content_copy_visible: bool = False,
) -> None:
    """
    Reusable Info Bar component.

    Args:
        text:                 Texto exibido na barra.
        bg_color:             Cor de fundo. Padrão: INFO_BG.
        border:               Borda CSS completa. Padrão: "1.5px solid INFO_BORDER".
        border_radius:        Raio da borda. Padrão: "4px".
        text_color:           Cor do texto. Padrão: "" (usa var(--color-info) do CSS).
        margin_bottom:        Espaço abaixo (valor CSS). Padrão: "".
        icon_title:           Nome do ícone Material Symbols exibido à esquerda. Padrão: "folder_copy".
        icon_visible:         Se True, exibe o ícone à esquerda. Padrão: False.
        content_copy_visible: Se True, exibe ícone content_copy à direita. Padrão: False.
    """
    _load_css()

    container_style = f"background:{bg_color};border:{border};border-radius:{border_radius}"
    if margin_bottom:
        container_style += f";margin-bottom:{margin_bottom}"

    text_style = ""
    if text_color:
        text_style = f" style='color:{text_color}'"

    left_icon = (
        f"<span class='info-bar-icon-left'>{icon_title}</span>"
        if icon_visible else ""
    )

    escaped_text = html_lib.escape(text, quote=True)
    right_icon = (
        f"<span class='info-bar-icon-right' title='Copiar' data-copy='{escaped_text}'>"
        f"content_copy</span>"
        if content_copy_visible else ""
    )

    st.markdown(
        f'<div class="info-bar-ds" style="{container_style}">'
        f"{left_icon}"
        f"<span class='info-bar-text'{text_style}>{text}</span>"
        f"{right_icon}"
        f"</div>",
        unsafe_allow_html=True,
    )

    if content_copy_visible:
        components.html(
            """<script>
            (function() {
                function showToast() {
                    var doc = window.parent.document;
                    var existing = doc.getElementById('info-bar-copy-toast');
                    if (existing) existing.remove();
                    var toast = doc.createElement('div');
                    toast.id = 'info-bar-copy-toast';
                    toast.textContent = 'Conteúdo copiado';
                    toast.style.cssText = [
                        'position:fixed',
                        'bottom:24px',
                        'left:50%',
                        'transform:translateX(-50%)',
                        'background:#333333',
                        'color:#fff',
                        'font-family:Roboto,sans-serif',
                        'font-size:14px',
                        'font-weight:400',
                        'padding:10px 20px',
                        'border-radius:8px',
                        'z-index:99999',
                        'pointer-events:none',
                        'opacity:1',
                        'transition:opacity 0.4s ease'
                    ].join(';');
                    doc.body.appendChild(toast);
                    setTimeout(function() { toast.style.opacity = '0'; }, 1800);
                    setTimeout(function() { toast.remove(); }, 2200);
                }
                function attachListeners() {
                    var els = window.parent.document.querySelectorAll('.info-bar-icon-right[data-copy]:not([data-listener])');
                    els.forEach(function(el) {
                        el.setAttribute('data-listener', '1');
                        el.addEventListener('click', function() {
                            var txt = el.getAttribute('data-copy');
                            window.parent.navigator.clipboard.writeText(txt).then(function() {
                                el.style.color = '#6A9B53';
                                setTimeout(function() { el.style.color = ''; }, 1500);
                                showToast();
                            });
                        });
                    });
                }
                setTimeout(attachListeners, 300);
            })();
            </script>""",
            height=0,
        )
