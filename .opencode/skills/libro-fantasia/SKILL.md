---
name: libro-fantasia
description: Generate and manage "Las Isles Errantes" fantasy book chapters
license: MIT
compatibility: opencode
metadata:
  project: 01-libro-fantasia
  language: es
  format: markdown
---

# Las Isles Errantes - Book Generation

This skill manages the fantasy book "Las Isles Errantes" written in Spanish.

## Project Structure

```
01-libro-fantasia/
├── AGENTS.md              # Project rules
├── .opencode/
│   └── skills/
│       └── libro-fantasia/ # This skill
├── capitulos/            # Chapter .md files (1-15)
├── capitulos_html/       # Individual HTML chapters
├── notas/                # Worldbuilding notes
├── personajes/           # Character profiles
├── index.html           # Book index
├── libro.html           # Consolidated book with navigation
└── libro.py            # Chapter processor script
```

## Chapter Structure

Chapters are markdown files in `capitulos/`:
- File naming: `XX_title.md` (e.g., `01_el_mapa.md`)
- Required: 15 chapters total

## Content Format

### Markdown Chapter Format

```markdown
# Capítulo X: Title

Narrative text here...

—Dialog speaker said.
```

### HTML Output Format

Convert dialogues to HTML:
```html
<p>Narrative text...</p>
<div class="dialog">—Speaker dialogue.</div>
```

Use `<div class="dialog">` for character dialogues.

## HTML Integration

To integrate chapters into `libro.html`:

1. Read each chapter from `capitulos/*.md`
2. Convert markdown to HTML
3. Replace `contenidoCapitulos[index]` with actual content
4. Keep chapters 1-3 original, replace 4-15 placeholders

## localStorage Features

`libro.html` uses localStorage for:
- `capitulo_actual` - Current chapter
- `scroll_pos` - Scroll position

Automatically save/restore on navigation.

## Writing Conventions

- Language: Spanish
- Style: Fantasy novel
- POV: Third person
- Tone: Literary with dialogue emphasis
- No comments in generated code

## Workflow

1. Write chapters in `capitulos/*.md`
2. Process with `libro.py` or manually convert to HTML
3. Integrate into `libro.html`
4. Test localStorage and navigation