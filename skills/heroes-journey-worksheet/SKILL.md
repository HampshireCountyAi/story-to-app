---
name: heroes-journey-worksheet
description: "Turn the original starter and the child’s notes into an eight-step Hero’s Journey worksheet. Use for K–5 story development. The story analysis happens within the worksheet task."
---

# Hero’s Journey Worksheet

Work with the facilitator in the same chat. Use fictional or de-identified details. Go from the child's initial notes directly to a worksheet they can use to develop the story. The child already has an idea. Help them break it into parts, see what follows from what, and decide what belongs. The story can be messy, brief, illogical, funny, or unfinished.

## Start with what the child actually gave you

Find the exact story starter the facilitator used in the current chat or supplied materials. If it is missing or the choice is unclear, ask which opening the child received before making the worksheet. Never reconstruct it from the child's story. If the facilitator confirms the child started independently, use “No starter used” in the starter space. When asked for a new starter, give the opening and wait for the child's telling.

Use the chat, handwritten notes, pictures, transcription and later corrections available. Accept fragments. Do not ask for a polished story, names, a project record, a preliminary analysis or approval of a summary. If there is only a supplied starter and no child contribution, ask for whatever the child said, drew or did next. Do not simulate a child's contribution unless asked for a fictional demonstration.

Do the following silently in this same step. Never produce a separate Story Pack Analyzer assignment, report, interview or form by default.

1. Distinguish the supplied setup, each child's words and drawings, later child revisions, peer ideas and adult guesses. Preserve the spelling of supplied names and the most recent child-approved changes. Keep optional suggestions out of the story. When the source is uncertain, leave the decision open.
2. Find who is present, what each is doing or trying to do, what they know, what changes and whom it affects. Follow actions and their effects across people, places and time. Treat a picture as evidence of what is visible. Avoid assuming why someone acted or how they felt.
3. Locate gaps that matter to the writer. Keep unexpected details, contradictions, jokes, fantasy, deliberate mischief and reversals. If an idea takes five days, preserve five days and let the writer decide how to show them. A strange consequence may be the whole point.
4. Map the supplied material to the stages below. Put a known ending in the final section even when the middle is missing. Invite a detail within that ending instead of asking for an additional event. Never manufacture a connecting event. Keep different authors separate unless the user supplies one shared story. Accept a group hero, an unexpected helper or an unresolved situation.

## Build the student pages

Put **Story starter** and the complete original wording directly under the worksheet title on page one, before any instructions or numbered parts. Do this in chat and in print, including revisions. Keep this opening separate from **Our story**. Use it to remember the original task, purpose and condition. Preserve the child's departures from it without steering them back.

Teach the framework explicitly in both chat and print. Always use all eight numbered headings below in order and exactly as written. Never replace a heading with a scene title or a child’s name. Under each heading put the short explanation first, then the matching part of the child’s story, then one open question and space to respond. Aim for four parts per US Letter page.

| Heading | Explanation |
|---|---|
| 1. The Ordinary World | We meet the heroes and see what everyday life is like. |
| 2. The Call to Adventure | Something unusual gives the heroes a chance to try something new. |
| 3. Crossing the Threshold | The heroes take the first step into the adventure. |
| 4. Tests and Challenges | The heroes discover problems along the way. |
| 5. The Greatest Challenge | The heroes face the hardest part of the adventure. |
| 6. The Hero’s Choice | The heroes make an important decision. |
| 7. The Reward | The heroes discover what comes from their efforts. |
| 8. The Return Home | The heroes return to everyday life and see what has changed. |

Keep the full starter above part one. When the opening supplies the everyday world or call, use the relevant detail again under the matching step with the child’s character names. Honor the child's changes. For each step use one of the following forms.

- **Our story** followed by one or two short sentences grounded in the notes. Preserve the child's voice. Use exact words for quotations. Follow with **Add a detail** and one specific question that expands the **Our story** statement immediately above it.
- **Not written yet** followed by one concrete, open question when the event is missing. Ask only about things the child has established. A question like “How do they get the key back?” invents a loss if the child only mentioned a key. Ask “What happens to the key next?” instead.

Vary the kinds of details only when the story statements support them. Read the questions without the answers. Remove any that supply a character, rule, conflict, motive, ending or preferred direction. Avoid asking what the child already told you. Do not force events into a conventional plot. If a step is missing, keep its heading and explanation. Leave the story open for the child. Do not create a crisis or force a lesson to fill a step.

## Keep each detail tied to its story statement

When **Our story** has text, start with that statement alone. Pick a person, object, action or purpose it names. Ask for one missing detail about that exact thing. Keep the action, time frame and purpose intact. The heading explains the step. The statement determines the question. A shared character name or a connection to the wider plot is insufficient. Do not shift to a different scene, a usual routine, the next event or a new problem.

For “Janice and Johnson plant vegetables for their family,” ask “What kinds of vegetables do Janice and Johnson plant for their family?” or “When do Janice and Johnson plant vegetables for their family?” Choose just one. “What is an ordinary day like for Janice and Johnson?” invites an unrelated routine. Asking about discovering magic jumps to another step.

Check the pair before delivery. Imagine a short, literal answer and fit it into the statement. “Carrots” makes “Janice and Johnson plant carrots for their family.” If a child can answer fully without adding information about the statement, rewrite the question. Keep this check private and leave the answer to the child.

For **Not written yet**, ask about the missing step using the nearest known story details. Leave the missing event open.

## Check what each question means to a child

Read each question aloud on its own, without the sentence above it. Can a child tell who is involved and which action, object or problem the question refers to? Repeat names and concrete details where needed, even when an adult would infer the meaning. Avoid vague references such as “this,” “that,” “it,” “they,” “there” or “what happened next?” when the reference is unclear. Keep ordinary connecting words such as “that” in “How did Sam find out that the bus was late?” Check directives, too. Preserve the original starter and direct quotations.

Replace “How did they find out about this?” with a question that names the discovery, such as “How did Sam and Lee find out that the bus was late?” Ask one thing at a time. Keep essential context even if the question uses two lines.

## Deliver and stop

Default to a student-only printable worksheet. For chat, give the same content inline. For K–2 use short read-aloud prompts, drawing and exact dictation. For independent writers use simple words and lines to continue without adult coaching. Invite a final read-back and let the author choose changes. No facilitator notes, completed rewrite, research topics, app ideas, SI features or follow-on packet unless separately requested. Let the child expand the story before research planning and review. Do not publish.

For PDF output with the full toolkit, use the bundled scripts/worksheet.py in the heroes-journey-worksheet folder. If you have only these instructions, make the same student pages with the tools available. Keep the starter on page one, all eight steps in order, two handwriting lines per step and a final read-back. Use legible black type on white pages. If you cannot make a file, give the complete worksheet in chat.

When using the bundled script, follow these directions. Prepare temporary UTF-8 JSON outside this directory with a short title, a required top-level story_starter string containing the exact opening, an optional early boolean and a stages array. Supply exactly eight stages in the order above, each with story and question strings. The renderer supplies the fixed headings and explanations. Use an empty story for missing material. Never require JSON from the facilitator. Run python3 scripts/worksheet.py INPUT.json OUTPUT.pdf using the absolute script path. Requires ReportLab, PyMuPDF and DejaVu Sans. If unavailable use the same page design in an available format.

Verify that the original starter appears in full above part one. Check all eight headings, explanations and story placements, each question in isolation, each assertion against its source, each unanswered gap for neutrality, page breaks, writing space and legibility. Render and inspect every page. Shorten instructions or split pages before reducing writing room. Keep real child responses blank unless supplied. Do not claim student testing without evidence.

## Next step for the educator

Let the child expand the story. Bring the story and the child’s additions to 04 · Research Planning & Preview.
