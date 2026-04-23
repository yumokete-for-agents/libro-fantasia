#!/usr/bin/env python3
import os
import re

base = "/sdcard/Documents/opencode-projects/01-libro-fantasia/capitulos"

chapters_data = [
    ("01_el_mapa.md", "El Mapa", 1),
    ("02_la_posada.md", "La Posada", 2),
    ("03_el_muelle.md", "El Muelle", 3),
    ("04_el_primer_indicio.md", "El Primer Indicio", 4),
    ("05_el_faro.md", "El Faro", 5),
    ("06_el_viaje.md", "El Viaje", 6),
    ("07_las_ruinas.md", "Las Ruinas", 7),
    ("08_el_observador.md", "El Observador", 8),
    ("09_el_diario.md", "El Diario", 9),
    ("10_la_decision.md", "La Decisión", 10),
    ("11_el_consejo.md", "El Consejo", 11),
    ("12_la_verdad.md", "La Verdad", 12),
    ("13_el_nuevo_equilibrio.md", "El Nuevo Equilibrio", 13),
    ("14_despedidas.md", "Despedidas", 14),
    ("15_el_regreso.md", "El Regreso", 15),
]

contents = []

for filename, title, num in chapters_data:
    filepath = f"{base}/{filename}"
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        
        # Clean: remove title line
        lines = content.split('\n')
        if lines and lines[0].startswith('#'):
            lines = lines[1:]
        
        # Remove markdown headers
        clean_lines = []
        for line in lines:
            line = line.strip()
            if not line:
                continue
            if line.startswith('#'):
                continue
            clean_lines.append(line)
        
        content = '\n'.join(clean_lines)
        
        # Convert to paragraphs
        paragraphs = []
        for line in content.split('\n\n'):
            line = line.strip()
            if not line:
                continue
            
            # Clean
            line = re.sub(r'\s+', ' ', line)
            line = line.strip()
            
            # Dialogue detection
            if '—' in line or line.startswith('--'):
                paragraphs.append(f'<div class="dialog">{line}</div>')
            else:
                paragraphs.append(f'<p>{line}</p>')
        
        chapter_html = '\n            '.join(paragraphs)
        contents.append(chapter_html)
        print(f"OK: {title}")
    else:
        print(f"MISSING: {filepath}")
        contents.append(f"<p>Capítulo {num}: {title}</p>")

# Output as JSON
import json
print(json.dumps(contents))
