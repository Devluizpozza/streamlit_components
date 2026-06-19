# Changelog — sat-ds

---

## [0.1.0] — 2026-06-18

### Novos componentes

- **`card_caption_ds`** — Card simples com ícone opcional à esquerda, título em negrito e subtítulo. Suporta borda, cor de fundo e border-radius customizáveis.

- **`fieldset_legend_ds`** — Card com borda no estilo `<fieldset>` e legend sobreposta à borda. Aceita de 1 a 4 campos dinâmicos (`label` + `value`) separados por divisórias verticais.

- **`loader_ds`** — Overlay de carregamento animado que cobre toda a tela. Suporta texto estático, steps sequenciais com pesos proporcionais e modo manual (loop infinito até `placeholder.empty()`). Exporta também `loader_ds_html()` para controle programático do ciclo de vida.

- **`record_ds`** — Ficha de identificação do contribuinte com razão social no cabeçalho e campos opcionais de CNPJ, IE e GERFE. Suporta ícone Material Symbols antes da razão social.

---

### Mudanças em componentes existentes

#### `accordeon_ds`
- Adicionados parâmetros `key` e `icon_color`: permitem colorir o ícone Material Symbols no header do expander por instância.
- CSS: `background: white` aplicado ao header quando o accordeon está aberto.
- CSS: adicionada regra `.network-diag-title` para títulos de introdução customizados dentro do accordeon.

#### `button_ds`
- Adicionados parâmetros `icon_width` e `icon_height` para controlar as dimensões do ícone SVG por instância (padrão: `"14px"`).
- CSS: cor do texto do botão atualizada para `var(--Components-Button-btn-secundary-text-icon, #fff)`.
- CSS: `font-family` atualizado de `sans-serif` para `Roboto, sans-serif`.
- Lógica de carregamento de CSS refatorada: o arquivo CSS base agora é lido diretamente em `css_parts` em vez de via `_load_css()` separado.

#### `card_dist_ds`
- HTML reestruturado: os campos de meta (itens e empresas) agora usam `card-dist-ds__meta-row` com label destacado em negrito (`card-dist-ds__meta-label`) e valor separados, em vez de texto concatenado (`"44.178 itens"`).
- CSS: adicionadas classes `.card-dist-ds__meta-row` e `.card-dist-ds__meta-label`.

#### `card_metric_ds`
- Parâmetro `action` renomeado para `delta_visible` (breaking change — atualizar chamadas existentes).
- Parâmetro `action_color` renomeado para `delta_color`.
- Adicionado `delta_bg_color`: aplica cor de fundo com padding e border-radius ao delta.
- Adicionados `footer_visible` e `footer_value`: exibem texto de rodapé em posição absoluta dentro do card via pseudo-elemento `::before`.
- Delta agora renderiza `"·"` quando `delta_visible=False`, mantendo o espaço reservado e evitando que o `value` mude de posição entre cards.
- CSS: âncora `justify-content: flex-start` aplicada ao stMetric — label, value e delta sempre ancorados ao topo.
- CSS: `margin-top: 14px` fixado no `stMetricValue` independente da presença do delta.
- CSS: tipografia padrão do delta definida no CSS base (10px, Roboto, uppercase).

#### `identification_field_ds`
- Removida a chamada a `inject_theme_css()`. A injeção das variáveis CSS do tema deve ser feita uma vez no nível do app.

#### `info_bar_ds`
- Adicionados parâmetros `border_radius`, `text_color`, `icon_visible`, `icon_title` e `content_copy_visible`.
- `icon_visible`: exibe ícone Material Symbols à esquerda do texto (configurável via `icon_title`).
- `content_copy_visible`: exibe ícone `content_copy` clicável à direita; ao clicar, copia o texto da barra para a área de transferência e exibe um toast de confirmação.
- CSS: `align-items` atualizado de `flex-start` para `center`; adicionado `gap: 10px`; novas classes `.info-bar-text`, `.info-bar-icon-left` e `.info-bar-icon-right`.

#### `panel_ds`
- Removida a chamada a `inject_theme_css()`. A injeção das variáveis CSS do tema deve ser feita uma vez no nível do app.

#### `tabs_ds`
- Removidas a chamada a `inject_theme_css()` e o cache por `st.session_state` — o CSS é injetado a cada render (compatível com `@st.fragment`).
- CSS: seletores das tabs inativas e ativas migrados de `.stTabs [role="tab"][aria-selected]` para `[data-testid="stTab"][data-testid][data-testid][data-testid][aria-selected]` com especificidade elevada (0,5,1) para garantir precedência em contextos aninhados.
- CSS: cores explícitas definidas (`#264529` inativa, `#333` ativa) em vez de variáveis de tema.
- CSS: adicionado override de `padding-top` via `[role="tabpanel"][role][role][role]` (especificidade 0,4,0).

---

### Mudanças de arquitetura

- **`inject_theme_css()` removido dos componentes individuais.** Anteriormente cada componente chamava `inject_theme_css()` internamente ao ser renderizado. A partir desta versão, a responsabilidade de injetar as variáveis CSS do tema é do app consumidor:

  ```python
  from theme import inject_theme_css
  inject_theme_css()  # chamar uma vez, no topo do app
  ```

  Componentes que usavam `from theme import ...` passaram a importar diretamente de `from theme.colors import ...`.

- **`CategoryType` exportado publicamente.** Agora disponível via `from components import CategoryType` além de `from components.card_metric_ds import CategoryType`.

- **`loader_ds_html()` exportado publicamente.** Disponível via `from components import loader_ds_html` para uso com `st.empty()`.

---

### Breaking changes

| O que mudou | Antes | Depois |
|---|---|---|
| Parâmetro do `card_metric_ds` | `action=True` | `delta_visible=True` |
| Parâmetro do `card_metric_ds` | `action_color="#..."` | `delta_color="#..."` |
| Injeção do tema | automática por componente | manual no app via `inject_theme_css()` |
