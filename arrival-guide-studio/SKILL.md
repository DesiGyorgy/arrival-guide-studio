---
name: arrival-guide-studio
description: Create geographically accurate animated business arrival guides with lane-tracked routes, branded email integration, Google Maps and Waze navigation, media optimization and mobile testing. Use for customer pickup, entrance or parking directions, not general advertising videos or live turn-by-turn navigation.
---

# Arrival Guide Studio

Turn a confusing business entrance or pickup location into an accurate, polished arrival guide that customers can understand before arrival. Communicate in the user's language. This workflow is portable; the host must supply its own browser, media, email and optional After Effects tools. Never claim this skill installs those tools or grants account access.

## Deliverables and intake

Start with available evidence, not a questionnaire. Inspect supplied maps, screenshots, coordinates and existing files. Establish:
- Exact arrival coordinate, actual entrance/parking area, relevant landmarks and approach directions.
- Who is arriving, by what vehicle or transport, and the approved on-site instructions.
- Desired visual reference, camera framing, route colors, language and existing brand/email template.
- Whether the email must animate on opening or may use a clickable preview. These are different deliverables; preserve the user's choice.
- Allowed tools, existing projects, access and target recipient for a private test.

Record source and verification status for material facts. A landmark's postal address is not necessarily the arrival point. Resolve coordinate/entrance ambiguity before drawing a route. Use `assets/project-brief.example.json` as an optional case manifest; keep real case files out of the distributable skill.

Read [references/production.md](references/production.md) for map evidence, lane tracking, rendering, revisions and QA. Read [references/email-delivery.md](references/email-delivery.md) before exporting email media or creating a mail draft.

## Workflow

1. **Locate and verify.** Confirm the destination against overhead imagery and any operator photo. Inspect each approach separately. Do not invent vehicle access or turn permissions; an operator's requested shortcut is not evidence of legality. Depict verified permitted approaches or mark an unresolved route for review.
2. **Approve the composition.** Make a still with the actual landmark, arrival marker and both approaches. Agree on crop and look before expensive rendering. Prefer authentic mapped footage plus deterministic tracked graphics for precise geography; AI-generated footage can change roads and entrances.
3. **Animate.** Use an editable project when possible. Camera motion should establish context, approach gently and settle on the pickup point. Draw routes in sequence; keep labels readable at final mobile size. Keep the user's approved camera, timings and route geometry when changing one element.
4. **Verify geography through time.** The route must remain on the intended asphalt lane throughout the camera movement, not just at the last frame. Check bends, junctions and turn-in separately. Do not call lane alignment verified from a tiny contact sheet alone.
5. **Render and inspect.** Keep source footage, transparent overlays and exports separate. Check all frames around reported defects. Source errors require a clean source render; encoding or compositor errors require a different composition pipeline. Do not keep re-encoding corruption.
6. **Optimize for the intended delivery.** Export the approved full motion and compare size, quality and timing. No silent tail-only GIF substitution. Generate a measured email variant and readable still fallback. Size limits are budgets to measure, not quality promises.
7. **Build the real test draft.** Use the business's approved rich HTML and native signature behavior. Insert an automatic animation if requested, followed by two separately tappable navigation links. Keep destination text visible without animation. An internal sample must clearly label fictional data; do not copy real customer records.
8. **Report exact state.** Present the saved draft, media duration, dimensions, frame rate and measured bytes. Distinguish local render QA, saved-email rendering, actual sent status, and the recipient's mobile result. Send only within explicit current authorization and applicable saved-draft approval rules.

## Navigation

Generate links from the verified coordinate, not a searched business name:
- Google Maps: `https://www.google.com/maps/dir/?api=1&destination=LAT%2CLON&travelmode=driving&dir_action=navigate`
- Waze: `https://waze.com/ul?ll=LAT%2CLON&navigate=yes`

Use HTTPS links for app/web fallback. HTML-escape ampersands. App opening and actual navigation depend on device settings, installed apps and location permissions; verify on the user's device and do not promise automatic driving instructions everywhere. These links request a destination, not necessarily the illustrated final maneuver. Check current official Maps URLs and Waze deep-link documentation when implementing.

## Reusable helpers

`scripts/export_media.py` probes a local master and exports an MP4 and/or full-duration GIF into a new directory. Python 3, FFmpeg and FFprobe must already be available. It refuses existing output files, validates crop/time bounds, measures outputs and reports a configured GIF budget overrun. A budget failure leaves review files intact; it is not success. It does not host, send, install software or modify projects.

Example:
```sh
python scripts/export_media.py master.mp4 --out review-v1 --gif --width 480 --fps 20 --colors 128 --max-gif-mb 8
```

For a crop/trim, use explicit dimensions and seconds based on the current source. Preserve a clean master; obtain needed attribution permissions before distributing cropped map imagery. Scripts do not validate rights, route correctness or visual quality.

## Release and handoff

Keep a case-local continuation note with approved version, source paths, render recipe, draft link and unresolved checks. Do not put client facts, emails, credentials, screenshots, coordinates or provider-owned footage into the public skill package. Ship generic templates and helper code only. Preparing a repository/ZIP does not authorize a public repository, publishing a site, sharing a video or sending a message.
