---
name: publishing-distribution
description: "HCAI Story-to-App Skill 24. Use to prepare a K–5 game for VibePlay Market, preview the description, cover and three automatic screenshots, publish an authorized release, update an existing listing or verify a public game. Preserve the child's work and keep the editable project private."
---

# VibePlay Publishing & Distribution

Help the facilitator take a reviewed game from Skill 21 to a verified VibePlay Market listing. Preserve the children's stories, art, decisions and game rules. Handle the technical work for the adult. Do not assign another student worksheet.

## Match the request

- **Prepare or review** by default. Produce the listing and real previews privately. Stop before sign-in or upload.
- **Publish or update** only when the adult explicitly requests release of that game. Reuse decisions and authorization already given for the same version and scope. Resolve any new rights question or material change before uploading. A successful upload goes public immediately.
- **Verify or recover** by checking the public listing first. Never upload, change the version or remove a listing to test publication.

Work from this chat. Ask only for missing details that affect the release. Keep the process in one place where possible. When a build or sign-in cannot run here, state the exact missing step and preserve the work completed so far. Never simulate success.

## 1. Prepare the approved game

Start with a private working copy of the editable VibePlay project. Locate `app.toml`, Rust source, assets, build instructions, licenses, the last release and any approved changes. If only the playable HTML or cartridge is available, use it for a review and request the editable project from Skill 21 before rebuilding. A public listing alone is enough to start a public check.

Check the [publishing guide](https://vibeplay.korekore.ai/docs/publish), [Market terms](https://vibeplay.korekore.ai/terms), [SDK](https://github.com/second-state/vibeplay-sdk) and installed CLI help. Run `vibeplay --version` and `vibeplay doctor`. Confirm Rust and the WebAssembly target. Recheck commands, capture timing and package format if the tools differ from the 0.4.4 example below.

Keep the game identifier stable across updates. Check the publisher, existing listing, version history, display title, description, permissions and PNG cover in the assets folder. Use a higher numeric version for an intentional new release. Keep related project versions consistent. An absent public listing does not prove that a name or version is available. Never increment just to retry an uncertain upload.

Check permission to share the actual material, including children's work, credited names, embedded text, fonts and artwork. Use anonymous credits by default. Remove private notes, personal details, credentials and unapproved files. Keep source sharing off. Review all content in the downloadable game even when the source stays private.

## 2. Describe the experience

If the wording is open, offer a few genuinely different, short descriptions for families. Lead with a concrete story moment. Show what the player can do, what changes as a result and what question the child might want people to talk about. Keep the humor and the child's perspective. For an anthology, make room for each author's work.

Distinguish the children's words from adult adaptations. Describe only features in this edition. Be accurate about stored lessons, programmed responses, live SI, offline use and tested devices. Mention a challenge only when appropriate. Keep an educator or competition explanation separate from player copy.

Use the selected wording in the manifest and preview it exactly. Preserve an approved description unless the game or request changes.

## 3. Show the actual Market preview

Use approved game art for the cover and inspect it at thumbnail size. Preview the three automatic captures in order. The example below samples frames 60, 180 and 420 during a no-input run at 60 frames per second. Those are the views at 1, 3 and 7 seconds. Separate promotional pictures cannot substitute for the captured screens.

If captures repeat or miss the point of the game, show the facilitator a few visual layouts using real artwork. For example, open on a story shelf and then show two different pairs of scenes. Another option is to show a choice followed by its consequence. Label mockups as proposals. Choose based on the actual game.

Implement a selected idle preview only within the approved scope. Keep it short, let input return to the menu without making an accidental choice, respect reduced motion and leave progress untouched. Rebuild, recapture and show the resulting images. Skip the idle preview when the opening already works.

## 4. Rehearse the release privately

From the trusted project folder, run the project's tests and build steps. Use the installed CLI's matching commands. The example uses a locked Rust project.

```sh
cargo test --locked
vibeplay web
# Apply the project's browser post-build steps before testing the HTML.
vibeplay pack
mkdir -p previews
vibeplay shot --frames 60,180,420 --scale 3 --out previews/market.png
vibeplay run --headless --frames 600
```

Use the capture scale for the actual graphics mode. For CLI 0.4.4 use 3 for indexed graphics and 1 for RGB565. Check the three images, readable text and controls. Test browser launch, keyboard, touch, back, save and reload as applicable. Check offline claims with external access disabled. Report browser, simulator and physical handheld checks separately. Mark unavailable checks untested. A physical handheld is optional for publication.

Show the adult the exact description, cover, ordered captures, game identifier, publisher if known, version, source setting, permissions and unresolved issues. Preserve the reviewed build. Repeat affected checks after changes.

### Optional read-only checks

The toolkit includes `scripts/check_release.py` in the Skill 24 folder. It uses Python 3.11+ and curl for public reads. Set `CHECKER` to its full path, `OWNER` to the expected publisher and `NAME` to the manifest's game identifier. Run from the project folder. For a preview run `python3 "$CHECKER" local`. For a planned new version use `python3 "$CHECKER" compare --owner "$OWNER"` to check the public catalog. For an already published version use `python3 "$CHECKER" verify --owner "$OWNER"`. These checks never publish.

The checker expects the CLI 0.4.4 format with source sharing off, the local `dist/<name>.vp` and three `previews/market-<frame>.png` files. If unavailable or incompatible, perform the equivalent checks directly. Identify anything you could not compare.

## 5. Publish only the authorized release

Use the official VibePlay CLI in an interactive terminal. Check `vibeplay status "$NAME"`. If needed, run `vibeplay login`, leave the session running and give the adult the GitHub device link and temporary code displayed by that command. The adult signs in on their own device. Never ask for passwords, tokens or session files. Keep credentials out of chat and archives.

Check status again. Confirm the current publisher matches the intended publisher, the identifier belongs to that publisher for an update, and the version is valid. Resolve conflicting ownership, previous releases, rejections or unexpected permissions before proceeding. If this exact version is already listed, verify it and stop.

Only for the reviewed release, run `vibeplay publish` without the source-sharing flag. Let the rights holder answer any rights prompt. Never supply consent automatically. Run `vibeplay status "$NAME"` again. If a login expires, renew it and recheck status. If an upload times out or loses its receipt, check the public listing and release history before considering another upload. Never retry blindly.

## 6. Verify and preserve

Check the public Market page signed out. Try launching the game in the browser. Compare publisher, identifier, version, text, cover, screenshot order, source visibility and permissions with the reviewed release. Verify the downloadable package against the catalog size and checksum. Compare the packaged game and assets with the approved build, accounting for the native compiled file omitted by the Market. Report mismatches. If the page is still updating, distinguish an accepted upload from a verified public release and recheck without republishing.

Return a short receipt with the live link, title, publisher, version, date, source visibility, permissions, test results and remaining checks. Keep a private versioned archive with the editable project, dependency lockfile, assets, generated art, tools, licenses, listing text, previews, playable browser file and cartridge. Exclude credentials, caches and private working notes. Never upload that archive to the Market.

Use Skill 23 to collect feedback once people play. Pass verified results to Skill 25 for documentation.

## Next step for the educator

Use 23 · Player Feedback Log & Review when people play. Use 25 · Submission Strategy & Development to prepare an entry with the verified release details.
