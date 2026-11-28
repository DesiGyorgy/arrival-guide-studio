# Email delivery and branded integration

## Preserve the intended experience

Clarify whether customers must see the animation immediately in the email or may tap to open a video. Never substitute a clickable thumbnail when the user requires automatic animation. Never describe a 3-second tail excerpt as the full arrival guide. A play triangle must have an actual working playback link; otherwise omit it.

MP4 is efficient for full-quality masters, but direct embedded video is not supported consistently across email clients. Animated GIF is a practical inline option, with limited colors, larger files and client-dependent animation support. Check current support documentation when advising on compatibility. No format guarantees automatic playback on every old device or client. Keep the location and navigation as real text/links, and provide a useful first frame if only a still is shown. Do not hide essential directions in later frames alone.

## Optimize with evidence

Set an initial download-size budget and a quality floor. Compare candidates using the exact approved full motion. Tune resolution, palette, dithering, fps and unneeded hold/flyover duration; assess each tradeoff at displayed mobile size. A 20 fps GIF often looks smoother than 12 fps but can be much larger. Static backgrounds or a restrained camera can compress better than moving aerial imagery. Redesign only with approval when it changes the approved experience.

Do not assume cropping an MP4 solves the GIF size. Measure the actual inline GIF separately. An MP4 of 12 MB can yield a GIF larger than 16 MB. Base64 MIME encoding adds about one third, plus signature/other attachments; recipient limits vary. Large full-motion GIFs can remain unacceptable even below Gmail's sender-side limit. Report this clearly rather than hiding it behind a successful draft save.

Use palette optimization and retain important route colors; global quantization may turn a rare cyan route gray or distort yellow. Examine path and label color in several frames. Avoid image-frame interpolation artifacts. Preserve map attribution or obtain an authorized alternative composition before public distribution.

## Compose the actual draft

Use the business's supplied, approved email template and native signature rules; do not ship another company's layout, legal clauses or payment terms. The sample asset here is a neutral block to restyle, not a replacement for an existing locked template.

Suggested insertion: pickup instructions → animation → Google Maps button → Waze button → remaining operational information. Use inline CSS and presentation tables, readable type, generous tap targets, and stacked buttons. Ensure a button's link remains clear even if its background styling is stripped. No JavaScript, iframe or essential CSS animation in email. Escape text and URL attributes. Keep the exact coordinate in both links; never accidentally route to the nearby landmark's entrance.

Insert the animation inline through the mail client's supported image-upload flow when needed. Local file paths and data URIs are not portable emailed images. CID images require real corresponding MIME parts; remotely hosted images require actual verified reachable URLs and appropriate access. Do not invent a hosting URL, publish an asset without authorization, or claim a private link works for all recipients. Exactly one approved signature; no duplicated manual logo.

For a demonstration, visibly mark 'INTERNAL DEMO — NOT A REAL BOOKING', use fictional names and example amounts/dates, and keep the real sender/recipient distinct from the sample customer. Do not create invoices or calendar bookings to support fictional examples. Add a short internal note explaining who the guide helps and why it was made. Save as a draft to the verified test recipient; do not send to staff based on a screenshot or a mentioned name alone.

## Verification and test report

Inspect the final saved draft's recipient/CC, full content, loaded inline image, both destination links, signature and attachment state. When the host has a saved-draft approval gate, preserve it. User permission to create a draft is not permission to send it. After an authorized send, verify SENT separately from delivery and mobile playback.

Ask the tester to observe: complete animation from start to end, smoothness and text readability, loading time/size on mobile data, Google Maps destination and Waze destination, app/web behavior, and the actual parking point. A working destination link does not prove that the plotted last maneuver is the route the app will choose. Record tested devices/clients and unresolved coverage without guaranteeing universal compatibility.

Official implementation sources to consult when needed:
- https://developers.google.com/maps/documentation/urls/get-started
- https://developers.google.com/waze/deeplinks/
- https://www.caniemail.com/features/image-gif/
