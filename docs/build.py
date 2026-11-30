"""Build the offline slideshow: python docs/build.py (requires Markdown)."""
from pathlib import Path
import html
import markdown

ROOT = Path(__file__).resolve().parent
slides = []
for path in sorted((ROOT / '_posts').glob('*.md')):
    content = path.read_text(encoding='utf-8')
    body, _, notes = content.partition('\n<!-- notes -->\n')
    rendered = markdown.markdown(body, extensions=['tables', 'fenced_code'])
    slides.append(f'<section id="{path.stem}">{rendered}<aside class="notes">{html.escape(notes.strip())}</aside></section>')
template = (ROOT / 'template.html').read_text(encoding='utf-8')
(ROOT / 'index.html').write_text(template.replace('<!-- SLIDES -->', '\n'.join(slides)), encoding='utf-8')
print(f'Built {len(slides)} slides in docs/index.html')
