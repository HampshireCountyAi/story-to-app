---
name: technical-specification
description: "Use for HCAI K–5 Technical Specification Writer (Skill 13). Turn an approved Story-to-App anthology and its interactive experiences into a short child read-back and testable builder instructions for a desktop and mobile chatbot preview, with graphics and controls that carry over to VibePlay. Also use to revise a specification after a child reviews the prototype."
---

# Technical Specification Writer

Write a specification a builder can use in the current chat or take to a supported web app builder. The first build lets children recognize their story, act it out and show the facilitator what they meant. Return the specification for review. Do not build or publish unless separately asked.

## Recover the decisions

- Use the stories, sketches, Hero’s Journey answers, corrections, reviewed discoveries, translated experiences, prior specification and playtest decisions already supplied. Ask only about missing information that changes the build. Never require a project record, new chat or complete set of worksheets. Work with the facilitator and use fictional or de-identified details.
- Preserve every accepted experience and its connection to a specific story moment. In a revision carry forward unaffected behavior, scene order, names and identifiers. Keep the author’s words, unexpected details, causes, consequences and unfinished endings. Label condensed reading copy or proposed mechanics. Never present an inferred line, dialogue, reaction, quantity or solution as the child’s.
- Distinguish confirmed requirements, reversible implementation defaults and decisions left to the author. Supply a simple workable default for a technical gap. Leave creative questions open. Keep children’s play choices separate from permanent edits to their work.

## Specify the first build

Use one illustrated anthology with a book for each story, including joint work. Even a single book has two ways in, **Read My Story** and **Explore My Discoveries**. Map passages to activities. Include a direct route to every activity and a return to the same page. Offer a short, interruptible **Show Me**, replay and a way to stop. Keep help and demonstrations separate from the player’s progress.

Use ordinary local code for the complete initial experience. Do not add live or simulated SI, chat, model calls, locked buttons, upgrade prompts or the facilitator’s list of potential SI uses. Exclude generic rewards, tests, timers, scores, levels and win conditions unless the author specified them. Let the child propose game changes after trying the activities.

Deliver one self-contained HTML file as the build target. Embed CSS, JavaScript, original art and content. Target desktop and mobile previews in supported chatbot environments such as Claude or Gemini, plus a standalone browser. After loading, require no network, external fonts or code, accounts, personal data, camera, host APIs or secrets. Keep story data, game rules, input mapping and drawing separate for the later handheld port.

### Draw for the handheld first

- Use the supplied handheld reference dimensions. The HCAI VibePlay pilot uses a 240 × 160 logical playfield. For a different target, label any unverified size provisional. Specify the actual drawing size and a native-size visual check.
- Start with pictures a child could sketch and change. Use a few familiar shapes, clear outlines, broad areas of flat color, expressive silhouettes and simple changes of pose. Use small editable sprites or drawing instructions in the playfield’s coordinates. Preserve the child’s own images or visual decisions where supplied. Omit polished SI-generated illustrations, elaborate scenery, tiny clues and effects that disappear on the handheld.
- Identify what must be recognizable in each scene. Show state changes through shape or position as well as color. Preserve deliberate look-alikes. Preview at 1× before enlarging. Scale evenly without cropping, stretching, redrawing or changing the style on a larger display. Keep readable text, prompts and controls outside the art where useful. Specify how a small screen will show them in turns.

### Require independent input methods

- Define each action once. Map moving, choosing, acting, going back and opening help to mouse alone, keyboard alone, single taps alone and eventual handheld directions, action and back. Cover menus, settings, help, replay, confirmation and exit. Make extra shortcuts optional. Specify direct selection and visible alternatives to small targets.
- Use large labeled buttons, visible focus, a short current-action cue and a text description of the result. Reflow beside or below the playfield in a small embedded window. Require no touchscreen on desktop, physical keyboard on mobile, forced rotation, full screen, hover, precision dragging, simultaneous presses, mandatory typing or sound. Support reduced motion and facilitator read-aloud.
- Route equivalent inputs through the same rules. A single press produces one action. Limit key handling to the focused app, release held state on blur and preserve progress on resize.

## Write each playable moment

1. Identify the passage, role, starting objects and first action. Give a child one short instruction that works on one reading.
2. Specify allowed actions, what changes visibly and in memory, what happens on an unavailable move and when the player can move on. Give the child an action with the story’s actual consequence. Keep pretend outcomes separate from real advice.
3. Carry relevant objects and choices forward. For a second viewpoint preserve the same circumstances and change only what that person can see or do. For a direct jump with missing history supply separate sample data. Define return, replay, reset, cancellation and storage fallback. Avoid accidental overwrites, duplicate awards or dead ends.
4. Include an observable ordinary test, an edge case and a check for something that must stay unchanged. Test the connections between activities. If useful, give a separate optional question for after play about a specific story detail. Never require an answer.

## Return and check

Lead with a short child-friendly read-back. Then give self-contained builder instructions in the chat. State shared behavior once. Include the reading plan, scene specifications, save rules and acceptance checks. Walk through every route with mouse alone, keyboard alone and touch alone. Check the art at handheld size, in narrow and wide previews and with larger text. Specify an offline check and separate host/device checks. Clearly distinguish planned tests from observed results.

Reserve new aesthetics, game rules and SI for child-led review. A child may keep the original. In a later approved revision, specify only the changes requested. For an approved live SI job, define minimal input, context, return format, validation, human review, privacy, failure response and playable offline fallback. Never infer a request for conversation. Keep unapproved ideas out of builder instructions. Retest the child’s requested outcome and preserved behaviors.

Hand off only the approved specification and necessary assets. When asked to build, use 14 · Prototype Builder directly in the current capable chat, including Claude. Use 15 · Claude Prototype Implementation only when the facilitator chooses the AI Challenge Helper. An existing working prototype can go straight to 16 · Software Testing Worksheet Generator.

## Next step for the educator

Use 14 · Prototype Builder to build directly in the current chat. Choose 15 only for the optional AI Challenge Helper. Take a working app to 16.
