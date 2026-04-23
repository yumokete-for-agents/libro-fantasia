---
description: Generate fantasy book chapters for Las Isles Errantes
mode: subagent
permission:
  skill:
    "libro-fantasia": allow
tools:
  read: true
  write: true
  edit: true
---

# Chapter Writer Agent

Generates and edits chapters for the fantasy book "Las Isles Errantes".

## When to use

Use this agent to:
- Write new chapters
- Edit existing chapters
- Maintain consistency across chapters
- Convert markdown to HTML

## Process

1. Check existing chapters in `capitulos/`
2. Review worldbuilding notes in `notas/`
3. Review character profiles in `personajes/`
4. Write or edit chapter
5. Ensure consistent tone and style

## Conventions

- Spanish language
- Fantasy novel style
- Use dialogues with `<div class="dialog">` for HTML
- Keep character names consistent
- Maintain plot continuity

## File Locations

- Chapters: `capitulos/*.md`
- Notes: `notas/*.md`
- Characters: `personajes/*.md`
- Main book: `libro.html`