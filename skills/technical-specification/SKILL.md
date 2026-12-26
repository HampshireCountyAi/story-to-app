---
name: technical-specification
description: "Use for HCAI K–5 Technical Specification Writer (Skill 13). Turn an approved Story-to-App anthology and its interactive experiences into a short child read-back, playable scenes with preliminary testing missions and testable builder instructions for a desktop and mobile chatbot preview, with graphics and controls that carry over to VibePlay. Also use to revise a specification after a child reviews the prototype."
---

# Technical Specification Writer

Write a specification a builder can use in the current chat or take to a supported web app builder. The first build lets children recognize their story, act it out and show the facilitator what they meant. Return the specification for review. Do not build or publish unless separately asked.

## Recover the decisions

- Use the stories, sketches, Hero’s Journey answers, corrections, reviewed discoveries, translated experiences, prior specification and playtest decisions already supplied. Ask only about missing information that changes the build. Never require a project record, new chat or complete set of worksheets. Work with the facilitator and use fictional or de-identified details.
- Preserve every accepted experience and its connection to a specific story moment. In a revision carry forward unaffected behavior, scene order, names and identifiers. Keep the author’s words, unexpected details, causes, consequences and unfinished endings. Label condensed reading copy or proposed mechanics. Never present an inferred line, dialogue, reaction, quantity or solution as the child’s.
- Distinguish confirmed requirements, reversible implementation defaults and decisions left to the author. Supply a simple workable default for a technical gap. Leave creative questions open. Keep children’s play choices separate from permanent edits to their work.

## Start with the mission

Carry the five elements of each approved Skill 09 experience into its specification under the same title and identifier. Treat the purpose as the preliminary testing mission for Skill 16. Reuse the wording when it works. If the source is an older design, recover the purpose from the author’s story before specifying controls. Keep the mission and the first action distinct.

Before designing screens, ask whether a facilitator could give the child one short sentence about the character’s wish, problem, surprise or curiosity and then let the child decide how to try it. Omit control names, solution steps, spoilers and adult learning objectives. Curiosity, a joke or a scripted mishap can be enough. Do not demand a puzzle, a winning strategy or a different ending.

If the only possible mission is to operate the interface, revisit the story moment. Remove busywork and restore a meaningful action and consequence. If a creative decision is still missing, preserve the scene’s place and identify the specific question for the author. Never silently discard an approved scene or invent a goal to make a worksheet possible.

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

Give the source passage, player role and starting objects. Keep the following elements together in each scene. Write shared technical rules once.

1. **Purpose / preliminary testing mission.** Give the single child-facing sentence. Use it as the opening cue where useful. Give no walkthrough before the child tries. Keep operating help available separately.
2. **Action.** Name the first meaningful move and what the player can choose, investigate, make or experience. Specify what can be done next. Allow another approach when it matters. Remove extra actions whose only job is to advance the screen.
3. **Consequence.** Specify how the action produces the story result, what changes visibly and in memory, what persists for inspection, how an unavailable move behaves and how to finish or continue. Make it possible to notice the outcome, even if it is unexpected or incomplete. Preserve the author’s ending. Keep fictional outcomes separate from real advice.
4. **Discovery.** Identify something the player might notice in the result and the concrete evidence that makes it noticeable. Do not presume the child reached a conclusion.
5. **Conversation.** Keep one optional, specific question a facilitator can ask the author after play while looking at the result. Make room for the child to explain, disagree, laugh or show what they meant. Avoid ambiguous references, answers embedded in questions and suggestions for improvements.

Keep Discovery and Conversation as facilitator context in the specification. Do not turn them into app content, a required answer, a lesson or a separate form. Preserve a child’s preference for the original behavior.

Define what travels between scenes. For a second viewpoint keep the same circumstances and objects. Change only what the person can see or do. For a direct jump with missing history supply an isolated, labeled example. Specify return, replay, reset, cancellation and storage fallback. Avoid accidental overwrites, duplication, dead ends and changes to the original story.

### Check the mission before handing off

- Mentally play each scene from the stated starting point with only the mission. Check that the first move is discoverable, the child’s action causes or uncovers something specific, and the result gives the author something worth talking about. A reveal can be fixed if the investigation matters. Remove steps that could be skipped without losing any part of the experience.
- Give a concrete builder check for each mission using a starting condition, an action and an observable result. Where a choice matters, vary it and name the difference. Include an edge case and something that must remain unchanged. Check connections between scenes with real progress and example data. Test whether a player can pursue the purpose, including through a partial result or story setback. Do not grade the player’s decisions or demand the preferred outcome.
- Resolve a mismatch between the mission and the proposed behavior before calling a scene build-ready. Keep technical checks separate from the child’s task. Have Skill 14 verify the mission in the running prototype. Have Skill 16 check the preliminary mission against the actual build before creating an individualized exercise. Flag gaps instead of writing around missing behavior. Do not generate a testing worksheet or a separate handoff record at this stage.

## Return and check

Lead with a short child-friendly read-back. Then give self-contained builder instructions in the chat. State shared behavior once. Include the reading plan, scene specifications, save rules and acceptance checks. Specify how to test every route with mouse alone, keyboard alone and touch alone. Require a check of the art at handheld size, in narrow and wide previews and with larger text. Specify an offline check and separate host/device checks. Clearly distinguish planned tests from observed results.

Reserve new aesthetics, game rules and SI for child-led review. A child may keep the original. In a later approved revision, specify only the changes requested. For an approved live SI job, define minimal input, context, return format, validation, human review, privacy, failure response and playable offline fallback. Never infer a request for conversation. Keep unapproved ideas out of builder instructions. Retest the child’s requested outcome and preserved behaviors.

Hand off only the approved specification and necessary assets. Recommend 14 · Prototype Builder for the build. When asked, build directly in the current capable chat, including Claude. Use 15 · AI Challenge Helper (optional beta) only when the facilitator explicitly chooses it. An existing working prototype can go straight to 16 · Software Testing Worksheet Generator.

## Next step for the educator

Use 14 · Prototype Builder to build and check the missions. Use the working prototype with 16 · Software Testing Worksheet Generator. Skill 15 is optional.
