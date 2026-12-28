---
name: standalone-conversion
description: "HCAI Story-to-App Skill 21. Use after child-led review to prepare an approved K–5 prototype for independent offline play as standalone HTML or a VibePlay browser and handheld game. Use for a faithful port, decisions about live SI features and offline testing before a community trial. Keep the original and the new build private."
---

# Standalone Application & VibePlay Conversion

Make the child's approved experience playable away from the original chat. Work with the facilitator. Keep the supervised prototype intact, including any live SI. Build in a private copy. Leave publishing, invitations and distribution for a separate request.

## Start from the child's version

Use the latest approved playable file or source, the child's decisions in this chat, the intended audience and devices, and the assets cleared for use. Ask only for missing information that affects the conversion. If you have only a preview, request the export or source needed to reproduce the behavior. Keep working on the parts you can inspect. Never require a project record or the full chat on another platform.

Choose the destination from the request.

- **Standalone HTML** for independent browser use. If the approved file already works offline, verify it and keep the working implementation.
- **VibePlay** for a browser edition and a handheld game. Go directly from the approved source to one VibePlay project. Skip a separate HTML conversion.

If the choice is unclear and affects the work, ask where people will play. Produce both routes only when requested.

Play or inspect each story and activity first. Follow the child's sequence from the player's purpose through the action, visible consequence and next choice. Check who can act, what each character knows, what can change and what must persist after leaving a scene. Preserve the child's wording, illustrations, reading support, story order, surprises and consequences. Keep multiple stories together when they belong together. Preserve a simple scripted moment if that is what the child designed. Do not add a timer, score, lesson, new art style or game mechanics during conversion.

## Decide what works away from the chat

Trace each action that depends on the host, an account, a network request, stored data or a model. Inspect the actual code and behavior. Distinguish live SI, saved responses, programmed rules and chance. Using SI to build an app says nothing about what runs during play. If there are no live dependencies, skip replacement planning.

Keep each feature's purpose clear. Use prior approvals. For an unresolved change, explain to the facilitator and child in plain language what the player can do now, what they could do offline and what they would lose. Offer only workable choices.

- Keep approved saved examples or a reviewed local collection when the player can choose from familiar content.
- Use an ordinary rule for a predictable result. Describe what the rule actually checks.
- Consider an on-device model only if the destination supports it. Verify redistribution rights, package size, memory, speed and a first run without a download. A cached model in a desktop browser is insufficient evidence for a handheld.
- Leave out a feature only with approval. Preserve a useful path back to play.

For example, if a live guide answers questions about any animal, a saved guide might know only three animals. Ask, “What should happen if someone asks about a fourth animal?” An approved answer might let the player pick a different animal. Never imply that a stored answer examined a new request or picture. Tell the player what is available at the point of use.

Confirm any change to meaning with the child through the facilitator before implementing it. If the child wants to redesign an interaction, use Skill 17 for their exact steps. Continue independent work while a decision is open. Never record a suggested answer as the child's decision.

Remove unnecessary uploads, remote storage, analytics, credentials, private notes, student identifiers and uncleared content from the independent copy. Check embedded data, art, audio, fonts and metadata. Use only approved local assets. Keep editable source private. If another tool is needed, pass only the cleared source, required assets and conversion instructions.

## Build the selected edition

### Standalone HTML

Deliver one locally openable HTML file with its styles, scripts, content and assets embedded. Replace chat-only functions with approved local behavior. Check mouse, keyboard and touch, a narrow mobile layout and a desktop window. Give dragging and text input usable alternatives where needed. Keep intended progress separate from temporary exploration. Check what happens when storage is unavailable. Tell the facilitator if a browser cannot retain progress.

### VibePlay

Check the [official VibePlay SDK](https://github.com/second-state/vibeplay-sdk), installed version and local help before building. Verify the toolchain with `vibeplay doctor`. Use an existing trusted project or start a compatible Rust project targeting WebAssembly. Confirm display dimensions, controls, storage and package limits for the target. Remove sample content.

Map every player action to reachable buttons. Use directional movement, visible focus, select and back. Map a drag to choosing an item and then its destination. Retain the ability to change a choice before confirmation if the child allowed it. Preserve free input when it matters. Switching to a fixed list requires approval if it changes what players can do. Check pause, cancel, exits, text wrapping and reading time at native size. Keep critical art legible without changing the child's style.

Use the same game logic for the web player and handheld. When supported, build the browser HTML with `vibeplay web` and package the handheld cartridge with `vibeplay pack`. Reapply any necessary browser controls after regeneration. Check the final files. Do not upload to the Market or release source.

## Verify and hand back

1. Start with a fresh profile or cleared test environment, no prior cache and external network access disabled. Open the actual deliverable outside the chat. Check that essential assets, content and controls work on first use.
2. Replay each child's intended action and consequence. Try missing or unfamiliar input, back, leaving and returning, save and resume, loss of focus, idle behavior and each supported reset. Verify that temporary choices and lasting decisions behave differently where intended. Check for unintended requests and personal information.
3. Check each relevant environment separately. Report browser input methods, simulator and physical handheld results separately. Mark each check passed, failed or untested. A browser run cannot establish a hardware result. Repair conversion errors and retest. Keep new design decisions with the child.
4. Return the private playable file or files, simple launch instructions, controls, a short before-and-after explanation for changed features and the actual test results. Distinguish saved, programmed and live behavior. If blocked, provide completed work, the precise missing requirement and the remaining steps. Never claim an unbuilt or untested edition works.

Offer the child a brief look at any meaningful change. Ask whether the result still does what they intended. Use Skill 16 if the child needs a guided review. Use Skill 23 to capture player feedback during sharing and review it with the child later. Leave release decisions to Skill 24.

## Next step for the educator

Use 23 · Player Feedback Log & Review when people try the game. Use 16 for a guided review with the child and 24 for publishing and distribution.
