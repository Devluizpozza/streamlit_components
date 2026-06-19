from pathlib import Path
import streamlit as st

_MANUAL_STEP_MS = 2500  # ms que cada step fica visível no modo manual (loop infinito)
_CSS_PATH = Path(__file__).parent / "css" / "loader_ds.css"


def _build_steps_css(steps: list[str], weights: list[float] | None = None) -> str:
    """Generates @keyframes for each step — shared between timed and manual modes."""
    n = len(steps)
    if weights is None or len(weights) != n:
        weights = [1 / n] * n
    cumulative = 0.0
    breakpoints: list[tuple[float, float]] = []
    for w in weights:
        start = cumulative * 100
        cumulative += w
        end = cumulative * 100
        breakpoints.append((start, end))

    parts: list[str] = []
    for i in range(n):
        start, end = breakpoints[i]
        if i == 0:
            kf = (
                f"@keyframes lds-kf-{i}{{"
                f"0%{{opacity:1}}"
                f"{end - 0.01:.3f}%{{opacity:1}}"
                f"{end:.3f}%{{opacity:0}}"
                f"100%{{opacity:0}}}}"
            )
        elif i == n - 1:
            kf = (
                f"@keyframes lds-kf-{i}{{"
                f"0%{{opacity:0}}"
                f"{start - 0.01:.3f}%{{opacity:0}}"
                f"{start:.3f}%{{opacity:1}}"
                f"100%{{opacity:1}}}}"
            )
        else:
            kf = (
                f"@keyframes lds-kf-{i}{{"
                f"0%{{opacity:0}}"
                f"{start - 0.01:.3f}%{{opacity:0}}"
                f"{start:.3f}%{{opacity:1}}"
                f"{end - 0.01:.3f}%{{opacity:1}}"
                f"{end:.3f}%{{opacity:0}}"
                f"100%{{opacity:0}}}}"
            )
        parts.append(kf)
    return "".join(parts)


def loader_ds_html(
    title: str = "Carregando dados...",
    status_text: str = "Começando o teste",
    duration_ms: int = 5000,
    steps: list[str] | None = None,
    step_weights: list[float] | None = None,
    manual: bool = False,
    countdown_seconds: int = 0,
) -> str:
    """
    Retorna o HTML completo do loader (CSS + overlay) como string.

    Use com st.empty().markdown(loader_ds_html(...), unsafe_allow_html=True)
    para poder remover o overlay via placeholder.empty().

    Args:
        title:             Título exibido no topo do card.
        status_text:       Texto estático na barra (ignorado quando steps é fornecido).
        duration_ms:       Duração total da animação em ms (modo timed).
        steps:             Textos exibidos sequencialmente conforme o progresso avança.
        step_weights:      Pesos proporcionais de cada step (devem somar ~1).
        manual:            Se True, loop verde→branco infinito até placeholder.empty().
        countdown_seconds: Duração base do ciclo em segundos (mínimo 15s aplicado internamente).
    """
    base_css = _CSS_PATH.read_text(encoding="utf-8")
    use_steps = steps and len(steps) > 1

    kf_css = ""
    if use_steps:
        if manual:
            cycle_ms = len(steps) * _MANUAL_STEP_MS
            kf_css = _build_steps_css(steps)
            anim = lambda i: f"lds-kf-{i} {cycle_ms}ms linear infinite"
        else:
            kf_css = _build_steps_css(steps, step_weights)
            anim = lambda i: f"lds-kf-{i} {duration_ms}ms linear forwards"

        spans = "".join(
            f'<span class="lds-s" style="animation:{anim(i)};">{step}</span>'
            for i, step in enumerate(steps)
        )
        dark_label = f'<span class="loader-ds-bar-label loader-ds-bar-label-multi">{spans}</span>'
        white_label = f'<span class="loader-ds-bar-label-white loader-ds-bar-label-multi">{spans}</span>'
    else:
        dark_label = f'<span class="loader-ds-bar-label">{status_text}</span>'
        white_label = f'<span class="loader-ds-bar-label-white">{status_text}</span>'

    if manual:
        _bar_seconds = max(round(countdown_seconds / 2), 8)
        overlay_class = ' class="loader-ds-manual loader-ds-manual-timed"'
        overlay_style = f"--loader-duration:{_bar_seconds * 1000}ms;"
    else:
        overlay_class = ""
        overlay_style = f"--loader-duration:{duration_ms}ms;"

    return (
        f"<style>{base_css}{kf_css}</style>"
        f'<div id="loader-ds-overlay"{overlay_class} style="{overlay_style}">'
        f'<div class="loader-ds-card">'
        f'<p class="loader-ds-title">{title}</p>'
        f'<div class="loader-ds-bar-wrapper">'
        f'<div class="loader-ds-bar-fill"></div>'
        f'<div class="loader-ds-bar-cover"></div>'
        f"{dark_label}{white_label}"
        f"</div>"
        f"</div>"
        f"</div>"
    )


def loader_ds(
    title: str = "Carregando dados...",
    status_text: str = "Começando o teste",
    duration_ms: int = 5000,
    steps: list[str] | None = None,
    step_weights: list[float] | None = None,
    manual: bool = False,
    countdown_seconds: int = 0,
) -> None:
    """
    Renderiza o loader overlay via st.markdown.

    Para controle programático do ciclo de vida, use loader_ds_html() com
    st.empty().markdown() em vez desta função.
    """
    st.markdown(
        loader_ds_html(
            title=title,
            status_text=status_text,
            duration_ms=duration_ms,
            steps=steps,
            step_weights=step_weights,
            manual=manual,
            countdown_seconds=countdown_seconds,
        ),
        unsafe_allow_html=True,
    )
