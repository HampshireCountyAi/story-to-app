# Student print materials

Render one US Letter PDF with an opening on each page and a reusable optional response sheet. Give the writer the selected pages. Do not generate a facilitator file.

Create temporary JSON outside the skill with the following fields. Replace the placeholders. Do not ask the user for structured data. Use the exact key names.

```json
{
  "edition": "Writer edition",
  "mode": "writer",
  "route": "short",
  "entries": [{
    "id": "A07",
    "title": "Short, concrete title",
    "place": "Place",
    "activity": "Doing one task together",
    "scene": ["Unnamed people do a familiar task for a clear purpose.", "One extraordinary condition."]
  }]
}
```

- Use writer for independent writing, oral for a read-aloud version. Use short for independent starters or notebook for the Story World Notebook handoff. The script supplies the ending question and neutral guidance. Do not repeat them in scene. Keep the first response optional and separate. Use the brief, unnamed models in decisions.md.
- With Python 3.9+, ReportLab, PyMuPDF and DejaVu Sans regular and bold available, invoke `python3 "$SKILL/scripts/render.py" "$WORK/input.json" "$WORK/output"`. Use the actual absolute skill and working directories. Set HCAI_FONTS to the directory of the two TTFs when needed. Do not edit the installed files for an individual user job.
- Inspect every rendered page at useful size. Check matching page order, story and title, hands-on readability in grayscale, headings, line breaks, unnamed participants, sufficient blank space, glyphs, footers. If an overflow or other error appears, edit for clarity or expand a temporary working layout. Keep the text comfortably sized. Re-render and inspect.
- With a requested alternative format or no rendering tools, reproduce the same fields in the available format. Be specific about print checks still pending. Do not claim a child trial.
