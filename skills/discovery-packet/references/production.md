# Produce and check the packet

Use the reviewed research, story and grade from the chat. Prepare private JSON in a working directory. Do not ask the facilitator to supply a technical file. The bundled example shows the schema. Replace every example with project-specific material before delivery.

## Render

Use Python 3.9+, ReportLab and DejaVu Sans regular and bold. If needed set HCAI_FONTS to the folder containing DejaVuSans.ttf and DejaVuSans-Bold.ttf. Set SKILL and WORK to the appropriate directories.

```sh
python3 "$SKILL/scripts/packet.py" "$WORK/lesson.json" "$WORK/Discovery-Packet.pdf"
pdftoppm -scale-to 1100 -png "$WORK/Discovery-Packet.pdf" "$WORK/proof"
```

Use the page contract in references/pages.md and the worked input in assets/birdsong.json. An environment without the renderer may use another tool or the chat equivalent. State any missing print checks.

## Inputs

- title, name (a short alias or “My work”), owner (possessive such as “your”), version (grade or edition), early (true for K–2), story (brief full sentences, using line breaks between short paragraphs), question (one concrete open question), checked (research review date), guide (facilitator background), safety (what an adult must check). Use only de-identified details.
- units in approved order. Give each an id like A1, a short question in short, and a words map of terms to brief reusable definitions. Usually 5–8 terms work well. The engine allows 3–9. Begin each SI term with ★ and a space. Keep the identical spelling, marker and definition everywhere. Reuse the whole topic bank on its five pages. shared is an optional list of the most useful terms for team pages. Include every starred term and at least one concept per topic. The renderer adds missing starred terms from the word bank.
- anchor is a clause after “In [owner] story,”. then_title is the approved reading title. activity follows “Another story”. history contains three [date, paragraph] pairs. retell contains First, Then and Later sentence stems. now_title, modern (two or three paragraphs), today, back (the method’s usefulness in this child's story), fit (what it could still miss). Use the two last fields for separate open responses. The modern reading itself includes a possible error and how someone can check. Cite each paragraph with separate bracketed source IDs. Introduce every bank word, including its star, in the readings. Double asterisks mark bold.
- add_title, keep (a fact from this story), already (a specific short stem), optional idea_stem (otherwise “In my app, I could…”), order (3–8 distinct terms from the bank in a varied order) and moments (3–8 concise phrases about actions or choices). Each side gets a blank automatically. Keep entries short enough to draw lines comfortably. No suggested pairs.
- focus gives adult guidance for each topic including factual basis, what an alternative adds, a possible error and a human check. Use examples and mark uncertainty. Do not provide a preferred invention. Keep the information needed for later SI and software work in the research or facilitator notes.
- sources contain group (short heading), id, title (source, author or organization and date if available), url (verified URL, or empty with locator for supplied evidence), and note (passage, claim and limitations). Use only cited sources. Review live material when needed. Repeat group names exactly to group related entries.

## Release checks

1. Confirm names, authorship, story details and topics against the supplied work. Check the historical and modern examples concern the same action. Mark comparisons and avoid unsupported claims about influence.
   Read each paragraph once without the prompts. Check that a child can hear why the change matters. For a longer passage, render all Then and Now pages and compare the answer lines and their spacing with the earlier version. If a page overflows, trim repetition or shorten the lead-in first. Preserve the explanation, citations, word banks, type size, prompt meaning and handwriting space. Recheck the rendered page.
2. Confirm the page route and numbers. Go from the introduction directly to the first topic. Check each Then / Now pair, four retelling prompts, practical benefit and remaining need, .0, unpaired choices, and three short responses on a single page. Keep the closing discussion and selection once. End there.
3. Check each term is defined, used accurately and carried forward. Keep the child’s answers open. Never turn a model’s guess into a safety decision. Separate adult verification from student work.
4. Inspect images of every page, including vocabulary, writing lines, white space between columns, page breaks and print instructions. Compare extracted text with input and test links. A layout error names the page or entry to shorten. Repair the cause, render and recheck. Preserve legibility, writing space and approved content. Adapt a working copy if special accommodations require a different page count.
5. Report the student print range and separate adult pages. Preserve existing responses and identifiers on revisions. Distinguish a layout test from use by children. Never claim the latter without evidence.
