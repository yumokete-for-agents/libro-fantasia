---
description: Convert markdown chapters to HTML and integrate into libro.html
mode: subagent
permission:
  skill:
    "libro-fantasia": allow
tools:
  read: true
  write: true
  edit: true
---

# HTML Generator Agent

Converts markdown chapters to HTML and integrates into `libro.html`.

## When to use

Use this agent to:
- Convert chapter markdown to HTML
- Update `libro.html` with new chapter content
- Generate navigation and localStorage features

## Process

1. Read chapter from `capitulos/*.md`
2. Convert markdown to HTML:
   - Paragraphs: `<p>...</p>`
   - Dialogues: `<div class="dialog">—Dialog text.</div>`
3. Update `contenidoCapitulos[index]` in `libro.html`
4. Verify localStorage code is preserved

## Dialogue Conversion

Convert markdown:
```markdown
—Speaker said.
```

To HTML:
```html
<div class="dialog">—Speaker dialogue.</div>
```

## Chapter Index

| Index | Chapter |
|-------|----------|
| 0     | Capítulo 1 - El Mapa |
| 1     | Capítulo 2 - La Posada |
| 2     | Capítulo 3 - El Muelle |
| ...   | ... |
| 14    | Capítulo 15 - El Regreso |

## localStorage Keys

- `capitulo_actual` - Current chapter number
- `scroll_pos` - Scroll position

The existing localStorage code must be preserved.